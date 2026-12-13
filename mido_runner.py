# -*- coding: utf-8 -*-

# -*- coding: utf-8 -*-
"""قسم السكريبتات: مخزن ملفات + مشغّل واحد في نفس الوقت.

مفيش أي سكريبتات مدمجة جوه الملف: أحمد بيضيف سكريبتاته بنفسه من لوحة
الأدمن (إضافة سكريبت -> ابعت الكود)، وبتتحفظ في فولدر scripts.

التشغيل في عملية منفصلة (subprocess) ببيئة منظّفة: السكريبت مبيشوفش
توكن البوت ولا أي مفتاح من مفاتيح السيرفر. اللي بيتبعت له PATH و
إعدادات لغة بس، وبيلف في فولدر مؤقت.

input() جوه السكريبت بيتحول لسؤال في تيليجرام: العملية الابنة بتكتب
علامة على المخرجات، والبوت بيبعت السؤال ويستنى الرد ويكتبه على stdin
بتاع العملية. الإلغاء بيقفل العملية.
"""

import io
import os
import queue
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time

NAME_RE = re.compile(r"^[A-Za-z0-9_-]{1,40}$")
MAX_OUTPUT = 3500
INPUT_TIMEOUT = 900
ASK_MARK = "\x1eASK\x1e"
CANCEL_GRACE = 3.0

DATA_DIR = os.environ.get("DATA_DIR") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
SCRIPTS_DIR = os.path.join(DATA_DIR, "scripts")

# الـ bootstrap اللي بيشتغل جوه العملية الابنة: بيحوّل input() لسؤال للبوت
BOOTSTRAP = r'''
import builtins, sys
_ASK = "\x1eASK\x1e"
def _ask(prompt=""):
    sys.stdout.write(_ASK + str(prompt).replace("\x1e", " ") + "\x1e\n")
    sys.stdout.flush()
    line = sys.stdin.readline()
    if not line:
        raise SystemExit("input closed")
    return line.rstrip("\n")
builtins.input = _ask
path = sys.argv[1]
with open(path, encoding="utf-8") as handle:
    source = handle.read()
scope = {"__name__": "__main__", "__file__": path, "__builtins__": builtins}
exec(compile(source, path, "exec"), scope)
'''


def child_env(workdir):
    """بيئة منظّفة: مفيش أي سر من بيئة البوت."""
    return {
        "PATH": "/usr/local/bin:/usr/bin:/bin",
        "LANG": "C.UTF-8",
        "LC_ALL": "C.UTF-8",
        "PYTHONIOENCODING": "utf-8",
        "PYTHONUNBUFFERED": "1",
        "HOME": workdir,
        "TMPDIR": workdir,
    }


def ensure_dir():
    try:
        os.makedirs(SCRIPTS_DIR, exist_ok=True)
    except OSError:
        pass


def clean_name(raw):
    text = (raw or "").strip()
    name = text.splitlines()[0].strip() if text else ""
    name = name.lstrip("/").strip()
    if name.lower().startswith("save "):
        name = name[5:].strip()
    if name.lower().endswith(".py"):
        name = name[:-3]
    return name if NAME_RE.match(name) else ""


def list_scripts():
    ensure_dir()
    try:
        names = [n[:-3] for n in os.listdir(SCRIPTS_DIR)
                 if n.endswith(".py") and NAME_RE.match(n[:-3])]
    except OSError:
        return []
    return sorted(names)


def read_script(name):
    if not NAME_RE.match(name or ""):
        return None
    path = os.path.join(SCRIPTS_DIR, "%s.py" % name)
    if not os.path.isfile(path):
        return None
    try:
        with io.open(path, encoding="utf-8") as handle:
            return handle.read()
    except OSError:
        return None


def write_script(name, code):
    ensure_dir()
    path = os.path.join(SCRIPTS_DIR, "%s.py" % name)
    with io.open(path, "w", encoding="utf-8") as handle:
        handle.write(code)
    return path


def delete_script(name):
    if not NAME_RE.match(name or ""):
        return False
    path = os.path.join(SCRIPTS_DIR, "%s.py" % name)
    if not os.path.isfile(path):
        return False
    try:
        os.remove(path)
        return True
    except OSError:
        return False


class Runner(object):
    """مشغّل سكريبت واحد في نفس الوقت، في عملية منفصلة ببيئة منظّفة."""

    def __init__(self):
        self.lock = threading.Lock()
        self.busy = False
        self.process = None
        self.thread = None
        self.cancelled = threading.Event()
        self.answers = queue.Queue()
        self.waiting = False
        self.chat_id = None
        self.ask_sender = None

    # ---------- الأسئلة ----------
    def _ask_user(self, prompt):
        if self.cancelled.is_set():
            return None
        question = (prompt or "").strip() or "السكريبت بيسأل (مفيش نص):"
        if self.ask_sender:
            self.ask_sender(self.chat_id, question)
        self.waiting = True
        try:
            answer = self.answers.get(timeout=INPUT_TIMEOUT)
        except queue.Empty:
            answer = None
        self.waiting = False
        return answer

    def answer(self, text):
        if not self.waiting:
            return False
        self.answers.put(text)
        return True

    def cancel(self):
        if not self.busy:
            return False
        self.cancelled.set()
        self.answers.put(None)
        process = self.process
        if process and process.poll() is None:
            try:
                process.terminate()
            except Exception:  # noqa: BLE001
                pass
        return True

    # ---------- التشغيل ----------
    def _run(self, chat_id, name, source, done):
        started = time.time()
        workdir = tempfile.mkdtemp(prefix="mido-script-")
        script_path = os.path.join(workdir, "%s.py" % name)
        output = []
        code = 0
        status = None
        try:
            with io.open(script_path, "w", encoding="utf-8") as handle:
                handle.write(source)
            self.process = subprocess.Popen(
                [sys.executable, "-I", "-u", "-c", BOOTSTRAP, script_path],
                stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT, env=child_env(workdir), cwd=workdir,
                text=True, bufsize=1, close_fds=True)
            assert self.process.stdout is not None
            for line in self.process.stdout:
                if line.startswith(ASK_MARK) and line.rstrip("\n").endswith("\x1e"):
                    prompt = line.rstrip("\n")[len(ASK_MARK):-1]
                    answer = self._ask_user(prompt)
                    if answer is None:
                        self.cancelled.set()
                        self._kill()
                        break
                    try:
                        self.process.stdin.write(answer + "\n")
                        self.process.stdin.flush()
                    except Exception:  # noqa: BLE001
                        break
                    continue
                output.append(line)
                if sum(len(part) for part in output) > 200000:
                    break
            return_code = self.process.wait(timeout=30)
            if self.cancelled.is_set():
                code = "cancelled"
            elif return_code != 0:
                code = return_code
        except subprocess.TimeoutExpired:
            self._kill()
            code = 1
            status = "السكريبت عدّى الوقت المسموح واتقفل"
        except Exception as error:  # noqa: BLE001
            code = 1
            status = "خطأ في التشغيل: %s" % error
        finally:
            self.waiting = False
            with self.lock:
                self.busy = False
            self.chat_id = None
            self.process = None
            shutil.rmtree(workdir, ignore_errors=True)

        body = "".join(output).strip()
        if status:
            body = (body + "\n" + status).strip()
        if len(body) > MAX_OUTPUT:
            body = body[:MAX_OUTPUT] + "\n… (الباقي اتقص)"
        try:
            done(name, code, round(time.time() - started, 1), body)
        except Exception:  # noqa: BLE001
            pass

    def _kill(self):
        process = self.process
        if not process:
            return
        try:
            process.terminate()
            process.wait(timeout=CANCEL_GRACE)
        except Exception:  # noqa: BLE001
            try:
                process.kill()
            except Exception:  # noqa: BLE001
                pass

    def start(self, chat_id, name, source, ask_sender, done):
        with self.lock:
            if self.busy:
                return False
            self.busy = True
        self.cancelled.clear()
        while not self.answers.empty():
            try:
                self.answers.get_nowait()
            except queue.Empty:
                break
        self.chat_id = chat_id
        self.ask_sender = ask_sender
        self.thread = threading.Thread(
            target=self._run, args=(chat_id, name, source, done), daemon=True)
        self.thread.start()
        return True


def result_card(name, code, seconds, body):
    if code == 0:
        head = "✅ <b>%s</b> خلص في %s ثانية" % (name, seconds)
    elif code == "cancelled":
        head = "⛔ <b>%s</b> اتلغى بعد %s ثانية" % (name, seconds)
    else:
        head = "❌ <b>%s</b> وقف بخطأ بعد %s ثانية" % (name, seconds)
    if not body:
        body = "(مفيش مخرجات)"
    return head + "\n\n<pre>" + _escape(body) + "</pre>"


def _escape(text):
    return (str(text).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))
