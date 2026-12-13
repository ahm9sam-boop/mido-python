# -*- coding: utf-8 -*-

"""عميل تيليجرام والتوجيه وسيرفر الويبهوك."""

from mido_core import *  # noqa: F401,F403
from mido_runner import *  # noqa: F401,F403


# ==================================================================
# tgclient.py
# ==================================================================
import json
import os
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid

API_BASE = os.environ.get("TELEGRAM_API_BASE", "https://api.telegram.org").rstrip("/")
MAX_MESSAGE = 4000


class Telegram(object):
    def __init__(self, token):
        self.token = token
        self._me = None

    # ---------- نداءات ----------
    def call(self, method, params=None, timeout=30):
        url = "%s/bot%s/%s" % (API_BASE, self.token, method)
        data = json.dumps(params or {}).encode("utf-8")
        request = urllib.request.Request(
            url, data=data, headers={"Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                payload = json.loads(response.read().decode("utf-8", "replace"))
        except urllib.error.HTTPError as error:
            body = error.read().decode("utf-8", "replace")[:300]
            print("[tg] %s HTTP %s: %s" % (method, error.code, body), flush=True)
            try:
                return json.loads(body)
            except Exception:  # noqa: BLE001
                return {"ok": False, "description": body}
        except Exception as error:  # noqa: BLE001
            print("[tg] %s failed: %s" % (method, error), flush=True)
            return {"ok": False, "description": str(error)}
        return payload

    def me(self):
        if self._me is None:
            payload = self.call("getMe")
            self._me = payload.get("result") or {}
        return self._me

    def set_webhook(self, url, secret_token=None):
        params = {"url": url, "allowed_updates": ["message", "callback_query"],
                  "drop_pending_updates": False}
        if secret_token:
            params["secret_token"] = secret_token
        return self.call("setWebhook", params)

    def delete_webhook(self):
        return self.call("deleteWebhook", {"drop_pending_updates": False})

    def webhook_info(self):
        return self.call("getWebhookInfo")

    # ---------- إرسال ----------
    def send(self, chat_id, text, html=False, kb=None, no_preview=False):
        if not chat_id:
            return None
        text = (text or "").strip("\n")
        if not text:
            return None
        first = None
        markup = kb if kb is not None else {
            "keyboard": [[{"text": "☰ القائمة"}]],
            "resize_keyboard": True, "is_persistent": True}
        for chunk in self.split_text(text):
            params = {"chat_id": chat_id, "text": chunk}
            if html:
                params["parse_mode"] = "HTML"
            if no_preview:
                params["link_preview_options"] = {"is_disabled": True}
            if markup is not None:
                params["reply_markup"] = markup
            payload = self.call("sendMessage", params)
            if first is None and payload.get("ok"):
                first = payload.get("result")
            markup = None
        return first

    def edit(self, chat_id, message_id, text, html=False, kb=None, no_preview=False):
        if message_id:
            params = {"chat_id": chat_id, "message_id": message_id, "text": text}
            if html:
                params["parse_mode"] = "HTML"
            if no_preview:
                params["link_preview_options"] = {"is_disabled": True}
            if kb is not None:
                params["reply_markup"] = kb
            payload = self.call("editMessageText", params)
            if payload.get("ok"):
                return
        self.send(chat_id, text, html=html, kb=kb, no_preview=no_preview)

    def answer_callback(self, callback_id, text=None, alert=False):
        params = {"callback_query_id": callback_id}
        if text:
            params["text"] = text
            params["show_alert"] = bool(alert)
        self.call("answerCallbackQuery", params)

    def typing(self, chat_id):
        self.call("sendChatAction", {"chat_id": chat_id, "action": "typing"})

    def upload(self, method, chat_id, field, filename, blob, content_type, caption=None,
               extra=None):
        boundary = "----mido" + uuid.uuid4().hex
        parts = []
        for key, value in (extra or {}).items():
            parts.append(("--%s\r\nContent-Disposition: form-data; name=\"%s\"\r\n\r\n%s\r\n"
                          % (boundary, key, value)).encode("utf-8"))
        parts.append(("--%s\r\nContent-Disposition: form-data; name=\"chat_id\"\r\n\r\n%s\r\n"
                      % (boundary, chat_id)).encode("utf-8"))
        if caption:
            parts.append(("--%s\r\nContent-Disposition: form-data; name=\"caption\"\r\n\r\n%s\r\n"
                          % (boundary, caption)).encode("utf-8"))
        head = ("--%s\r\nContent-Disposition: form-data; name=\"%s\"; filename=\"%s\"\r\n"
                "Content-Type: %s\r\n\r\n" % (boundary, field, filename, content_type))
        parts.append(head.encode("utf-8"))
        parts.append(blob)
        parts.append(("\r\n--%s--\r\n" % boundary).encode("utf-8"))
        body = b"".join(parts)
        request = urllib.request.Request(
            "%s/bot%s/%s" % (API_BASE, self.token, method), data=body,
            headers={"Content-Type": "multipart/form-data; boundary=%s" % boundary})
        try:
            with urllib.request.urlopen(request, timeout=120) as response:
                return json.loads(response.read().decode("utf-8", "replace"))
        except Exception as error:  # noqa: BLE001
            print("[tg] %s failed: %s" % (method, error), flush=True)
            return {"ok": False}

    def get_file_bytes(self, file_id):
        payload = self.call("getFile", {"file_id": file_id})
        path = (payload.get("result") or {}).get("file_path")
        if not path:
            raise RuntimeError("getFile failed")
        url = "%s/file/bot%s/%s" % (API_BASE, self.token, path)
        with urllib.request.urlopen(url, timeout=120) as response:
            return response.read()

    @staticmethod
    def split_text(text):
        chunks = []
        rest = text or ""
        while len(rest) > MAX_MESSAGE:
            cut = rest.rfind("\n", 0, MAX_MESSAGE)
            if cut < MAX_MESSAGE // 2:
                cut = MAX_MESSAGE
            chunks.append(rest[:cut])
            rest = rest[cut:]
        if rest:
            chunks.append(rest)
        return chunks


class Store(object):
    """تخزين مؤقت بمدة صلاحية، في الميموري وبيتحفظ على الديسك لو أمكن."""

    def __init__(self, path=None):
        self.path = path
        self.lock = threading.Lock()
        self.data = {}
        if path:
            try:
                with open(path, encoding="utf-8") as handle:
                    loaded = json.load(handle)
                    if isinstance(loaded, dict):
                        self.data = loaded
            except Exception:  # noqa: BLE001
                self.data = {}

    def _purge(self):
        now = time.time()
        for key in list(self.data):
            value = self.data[key]
            if isinstance(value, dict) and value.get("exp") and value["exp"] < now:
                self.data.pop(key, None)

    def _flush(self):
        if not self.path:
            return
        try:
            directory = os.path.dirname(self.path)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(self.path + ".tmp", "w", encoding="utf-8") as handle:
                json.dump(self.data, handle, ensure_ascii=False)
            os.replace(self.path + ".tmp", self.path)
        except Exception:  # noqa: BLE001
            pass

    def get(self, key, default=None):
        with self.lock:
            self._purge()
            item = self.data.get(key)
            if not item:
                return default
            return item.get("value", default)

    def set(self, key, value, ttl=None):
        with self.lock:
            self.data[key] = {"value": value, "exp": time.time() + ttl if ttl else None}
            self._flush()

    def delete(self, key):
        with self.lock:
            self.data.pop(key, None)
            self._flush()


# ==================================================================
# bot.py
# ==================================================================
import os
import re
import threading
import time


OWNER_ID = int(os.environ.get("OWNER_ID") or 0)
ADMIN_IDS = {int(x) for x in (os.environ.get("ADMIN_IDS") or "").replace(" ", "").split(",") if x}
if OWNER_ID:
    ADMIN_IDS.add(OWNER_ID)


def is_admin(user_id):
    return user_id in ADMIN_IDS


class Bot(object):
    def __init__(self, token, data_dir=None):
        self.tg = Telegram(token)
        self.data_dir = data_dir or os.environ.get("DATA_DIR") or os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "data")
        self.store = Store(os.path.join(self.data_dir, "state.json"))
        self.runner = Runner()
        self.lock = threading.Lock()

    # ---------------- الإخفاء ----------------
    def hidden(self):
        return set(self.store.get("hidden") or [])

    def is_hidden(self, data):
        hidden = self.hidden()
        feature = hidden_feature(data)
        if data in hidden or feature in hidden:
            return True
        if (feature == "quiz" or feature.startswith("stu_")) and "stu" in hidden:
            return True
        if feature.startswith("svc_") and "svc" in hidden:
            return True
        return False

    # ---------------- التوجيه ----------------
    def handle_update(self, update):
        try:
            if update.get("callback_query"):
                self.handle_callback(update["callback_query"])
                return
            message = update.get("message")
            if message:
                self.handle_message(message)
        except Exception as error:  # noqa: BLE001
            print("[update] %s" % error, flush=True)

    # ---------------- الرسائل ----------------
    def handle_message(self, msg):
        chat = msg.get("chat") or {}
        sender = msg.get("from") or {}
        if chat.get("type") != "private" or not sender.get("id"):
            return
        chat_id = chat["id"]
        user_id = sender["id"]
        text = (msg.get("text") or "").strip()

        if not text and (msg.get("photo") or msg.get("document") or msg.get("voice")
                         or msg.get("audio") or msg.get("video") or msg.get("video_note")):
            self.handle_file(msg)
            return
        if not text:
            return

        # رد على رسالة تحويل لمستخدم تاني (زي الأصل: relay)
        reply_to = (msg.get("reply_to_message") or {}).get("message_id")
        if is_admin(user_id) and reply_to:
            target = self.store.get("relay:%s" % reply_to)
            if target:
                self.tg.send(target, "📩 <b>رد من الإدارة:</b>\n\n" + esc(text), html=True)
                self.tg.send(chat_id, "✅ الرد اتبعت للمستخدم.")
                return

        # أسئلة سكريبت شغال
        if self.runner.waiting and self.runner.chat_id == chat_id:
            if self.runner.answer(text):
                return

        try:
            if text in ("/start", "/menu", "☰ القائمة"):
                self.send_menu(chat_id)
                return
            if text == "/cancel":
                if is_admin(user_id) and self.runner.cancel():
                    self.tg.send(chat_id, "⛔ بوّقف السكريبت.")
                else:
                    self.tg.send(chat_id, "مفيش حاجة شغالة.")
                return
            if text == "/admin":
                if not is_admin(user_id):
                    self.tg.send(chat_id, "الأمر ده للإدارة بس 🙏")
                    return
                self.tg.send(chat_id, HID_MSG, html=True,
                             kb=admin_kb(self.hidden(), list_scripts()))
                return
            if text == "/new":
                self.store.delete("chat:%s" % user_id)
                self.store.delete("state:%s" % user_id)
                self.tg.send(chat_id, "تمام، مسحت سياق المحادثة ونبدأ من جديد 🙂")
                return
            if text == "/help":
                self.tg.send(chat_id, HELP_MSG, html=True, kb=back_kb())
                return

            state = self.store.get("state:%s" % user_id)
            if state:
                self.store.delete("state:%s" % user_id)
                self.run_service_input(chat_id, state, text)
                return

            if self.store.get("contact:%s" % user_id):
                self.store.delete("contact:%s" % user_id)
                if self.is_hidden("contact"):
                    self.tg.send(chat_id, "التواصل مع المالك مش متاح حاليًا 🙏")
                    return
                self.relay_to_owner(sender, text)
                self.tg.send(chat_id, "✅ رسالتك وصلت للمالك، ورده هييجيك هنا.")
                return

            # كود سكريبت جديد من الأدمن
            pending = self.store.get("script_add:%s" % user_id)
            if pending:
                self.finish_script_add(chat_id, user_id, pending, text)
                return

            if self.is_hidden("ai"):
                self.tg.send(chat_id, "المساعد الذكي مش متاح حاليًا 🙏")
                return
            self.tg.typing(chat_id)
            reply = self.ask_chat(user_id, text)
            for chunk in self.tg.split_text(reply):
                self.tg.send(chat_id, chunk)
        except Exception as error:  # noqa: BLE001
            print("[message] %s" % error, flush=True)
            self.tg.send(chat_id, "حصلت مشكلة بسيطة، جرب تاني بعد شوية 🙏")

    # ---------------- الملفات ----------------
    def handle_file(self, msg):
        chat_id = msg["chat"]["id"]
        user_id = msg["from"]["id"]
        state = self.store.get("state:%s" % user_id)
        if state and self.is_hidden(state_feature(state)):
            self.store.delete("state:%s" % user_id)
            self.tg.send(chat_id, "الخدمة دي مش متاحة حاليًا 🙏")
            return
        if msg.get("photo") and state == "imgpdf":
            photos = self.store.get("imgpdf:%s" % user_id) or []
            if len(photos) >= 10:
                self.tg.send(chat_id, "وصلت للحد الأقصى (10 صور)، دوس «تم إنشاء PDF» 👆")
                return
            best = msg["photo"][-1]
            if (best.get("file_size") or 0) > 8000000:
                self.tg.send(chat_id, "الصورة دي كبيرة أوي، ابعتها أصغر 🙏")
                return
            photos.append(best["file_id"])
            self.store.set("imgpdf:%s" % user_id, photos, 900)
            self.tg.send(chat_id, "📸 وصلت الصورة %d (من 10)" % len(photos))
            return
        if msg.get("document") and state == "pdf_summary":
            self.store.delete("state:%s" % user_id)
            pdf_summary(self.tg, chat_id, msg["document"])
            return
        if state == "transcribe":
            if msg.get("text") and re.match(r"^https?://\S+$", msg["text"].strip()):
                self.store.delete("state:%s" % user_id)
                transcribe_url(self.tg, chat_id, msg["text"].strip())
                return
            source = msg.get("voice") or msg.get("audio") or msg.get("video_note") \
                or msg.get("video") or msg.get("document")
            if source:
                mime = "audio/mpeg"
                if msg.get("voice"):
                    mime = "audio/ogg"
                elif msg.get("video") or msg.get("video_note"):
                    mime = "video/mp4"
                elif source.get("mime_type"):
                    mime = source["mime_type"]
                self.store.delete("state:%s" % user_id)
                transcribe(self.tg, chat_id, source["file_id"], mime,
                                 source.get("file_size") or 0)

    # ---------------- الأزرار ----------------
    def handle_callback(self, cq):
        data = cq.get("data") or ""
        sender = cq.get("from") or {}
        user_id = sender.get("id")
        message = cq.get("message") or {}
        chat_id = (message.get("chat") or {}).get("id")
        message_id = message.get("message_id")
        if not chat_id:
            return
        if self.is_hidden(data) and not is_admin(user_id):
            self.tg.answer_callback(cq["id"], "الخدمة دي مش متاحة حاليًا 🙏", True)
            return
        self.tg.answer_callback(cq["id"])
        try:
            self.route_callback(data, user_id, chat_id, message_id)
        except Exception as error:  # noqa: BLE001
            print("[callback %s] %s" % (data, error), flush=True)
            self.tg.send(chat_id, "حصلت مشكلة في الخدمة دي، جرب تاني 🙏", kb=svc_back_kb())

    def route_callback(self, data, user_id, chat_id, message_id):
        tg = self.tg
        hidden = self.hidden()

        if data == "menu":
            self.send_menu(chat_id)
        elif data == "new":
            self.store.delete("chat:%s" % user_id)
            self.tg.send(chat_id, "تمام، مسحت سياق المحادثة ونبدأ من جديد 🙂")
        elif data == "help":
            tg.edit(chat_id, message_id, HELP_MSG, html=True, kb=back_kb())
        elif data == "contact":
            self.store.set("contact:%s" % user_id, "1", 900)
            tg.edit(chat_id, message_id, CONTACT_PROMPT, html=True, kb=contact_kb())
        elif data == "cancel_contact":
            self.store.delete("contact:%s" % user_id)
            self.send_menu(chat_id)
        elif data == "cancel_state":
            self.store.delete("state:%s" % user_id)
            self.store.delete("imgpdf:%s" % user_id)
            self.store.delete("script_add:%s" % user_id)
            self.send_menu(chat_id)
        elif data == "ai":
            tg.edit(chat_id, message_id, AI_MSG, html=True, kb=back_kb())
        elif data == "quiz":
            tg.edit(chat_id, message_id, "📝 <b>امتحانات تدريبية وحلولها</b>\n\nاختار نظامك الأول 👇",
                    html=True, kb=track_kb("quiz"))
        elif data in ("quiz_th", "quiz_bac"):
            system = "ثانوية عامة مصرية" if data == "quiz_th" else "باكالوريا مغربية"
            self.set_state(user_id, chat_id, message_id, data,
                           QUIZ_ASK + "\n\n(النظام: " + system + ")")
        elif data == "stu":
            tg.edit(chat_id, message_id,
                    "🎓 <b>قسم الطالب</b>\n\nأدوات للمذاكرة والامتحانات، ثانوية عامة وباكالوريا 👇",
                    html=True, kb=student_kb(hidden))
        elif data == "stu_sum":
            tg.edit(chat_id, message_id, "🧮 <b>حاسبة المجموع</b>\n\nاختار نظامك 👇",
                    html=True, kb=track_kb("sum"))
        elif data == "sum_th":
            self.set_state(user_id, chat_id, message_id, data,
                           "🧮 <b>حاسبة مجموع الثانوية العامة</b>\n\nابعت درجاتك بالشكل ده:\n"
                           "عربي 70 انجليزي 60 فيزيا 55 كيمياء 60 أحياء 55 جبر 30 هندسة 30\n"
                           "(المجموع الكلي 410)")
        elif data == "sum_bac":
            self.set_state(user_id, chat_id, message_id, data,
                           "🧮 <b>حاسبة معدل الباكالوريا</b>\n\nابعت نقط المواد من 20 بالشكل ده:\n"
                           "رياضيات 15 فيزياء 14 عربية 12 فرنسية 13")
        elif data == "stu_countdown":
            countdown(tg, chat_id, message_id)
        elif data == "stu_flash":
            tg.edit(chat_id, message_id, "📇 <b>مراجعة سريعة</b>\n\nاختار نظامك 👇",
                    html=True, kb=track_kb("flash"))
        elif data in ("flash_th", "flash_bac"):
            self.set_state(user_id, chat_id, message_id, data,
                           "📇 <b>مراجعة سريعة</b>\n\nقولي المادة أو الدرس، "
                           "مثال: «فيزياء - الكهربية» أو «تاريخ - الحملة الفرنسية»")
        elif data == "flash_show":
            answers = self.store.get("flash:%s" % chat_id)
            self.store.delete("flash:%s" % chat_id)
            if answers:
                tg.send(chat_id, "✅ <b>الإجابات:</b>\n\n" + answers, html=True,
                        kb=stu_back_kb())
            else:
                tg.send(chat_id, "مفيش مراجعة شغالة، ابدأ واحدة من قسم الطالب 🙂",
                        kb=stu_back_kb())
        elif data == "stu_plan":
            tg.edit(chat_id, message_id, "🗓 <b>جدول مذاكرة</b>\n\nاختار نظامك 👇",
                    html=True, kb=track_kb("plan"))
        elif data in ("plan_th", "plan_bac"):
            self.set_state(user_id, chat_id, message_id, data,
                           "🗓 <b>جدول مذاكرة</b>\n\nابعت موادك وعدد ساعاتك في اليوم، "
                           "مثال: «فيزياء وكيمياء وعربي، 6 ساعات يوميًا»")
        elif data == "stu_spell":
            self.set_state(user_id, chat_id, message_id, "spell",
                           "✍️ <b>تصحيح إملائي ولغوي</b>\n\nابعت النص اللي عايز تتصحح:")
        elif data == "stu_calc":
            self.set_state(user_id, chat_id, message_id, "calc",
                           "🔢 <b>حاسبة علمية</b>\n\nابعت المسألة، مثال: (5+3)*2^3 أو sqrt(144) + sin(30)\n"
                           "المدعوم: + - * / ^ % أقواس sqrt sin cos tan log ln abs pi e "
                           "(الزوايا بالدرجات)")
        elif data == "stu_units":
            self.set_state(user_id, chat_id, message_id, "units",
                           "📏 <b>تحويل وحدات</b>\n\nابعت مثلًا: 10 km mile أو 70 kg باوند أو 36 c f\n"
                           "المدعوم: km mile, m قدم, cm بوصة, kg باوند, g أونصة, l جالون, c f")
        elif data == "stu_fact":
            fact_of_day(tg, chat_id, message_id)
        elif data == "stu_tip":
            tip_of_day(tg, chat_id, message_id)
        elif data == "pdf_summary":
            self.set_state(user_id, chat_id, message_id, "pdf_summary",
                           "📚 <b>تلخيص محاضرات</b>\n\nابعت ملف الـ PDF دلوقتي وهطلعلك ملخص "
                           "منظم بالنقاط.\n(الملفات النصية بس، الاسكان الممسوح مش مدعوم، ولحد 10 ميجا)")
        elif data == "transcribe":
            self.set_state(user_id, chat_id, message_id, "transcribe",
                           "🎙 <b>تفريغ محاضرات</b>\n\nابعت رسالة صوتية أو ملف صوت/فيديو دلوقتي "
                           "وأنا أفرغهولك نص.\n(لحد 19 ميجا)")
        elif data == "isl":
            tg.edit(chat_id, message_id, "🕌 <b>إسلاميات</b>\n\nاختار اللي عايزه:",
                    html=True, kb=isl_kb())
        elif data == "svc":
            tg.edit(chat_id, message_id, SVC_MENU_MSG, html=True, kb=services_kb(hidden))
        elif data == "tel":
            tg.edit(chat_id, message_id, TEL_ROOT_MSG, html=True, kb=tel_root_kb())
        elif data.startswith("tel_"):
            self.route_tel(data, chat_id, message_id)
        elif data == "scripts":
            names = list_scripts()
            tg.edit(chat_id, message_id, SCRIPTS_MSG, html=True,
                    kb=scripts_kb(names, admin=is_admin(user_id)))
        elif data == "scr_add":
            if not is_admin(user_id):
                tg.send(chat_id, "الإضافة للأدمن بس 🙏")
                return
            self.store.set("script_add:%s" % user_id, "1", 900)
            tg.edit(chat_id, message_id,
                    "➕ <b>إضافة سكريبت</b>\n\nابعت الاسم في أول سطر، والكود بعده، كده:\n\n"
                    "<code>my_script\nprint(\"hello\")\nname = input(\"اسمك؟\")</code>\n\n"
                    "أو ابعت الاسم بس في رسالة، وبعدها ابعت الكود في رسالة تانية.",
                    html=True, kb=back_kb())
        elif data.startswith("scr:"):
            self.run_script(chat_id, data[4:], user_id)
        elif data == "scr_stop":
            if self.runner.cancel():
                tg.send(chat_id, "⛔ بوّقف السكريبت.")
            else:
                tg.send(chat_id, "مفيش سكريبت شغال.")
        elif data.startswith("scr_del:"):
            name = data[8:]
            if not is_admin(user_id):
                tg.send(chat_id, "الحذف للأدمن بس 🙏")
                return
            ok = delete_script(name)
            tg.edit(chat_id, message_id,
                    ("🗑 اتشال السكريبت <b>%s</b>" if ok else "مفيش سكريبت بالاسم ده") % esc(name),
                    html=True, kb=scripts_kb(list_scripts(), admin=True))
        elif data.startswith("adm_toggle:"):
            if not is_admin(user_id):
                tg.send(chat_id, "ده للأدمن بس 🙏")
                return
            key = data[11:]
            hidden = self.hidden()
            if key in hidden:
                hidden.discard(key)
            else:
                hidden.add(key)
            self.store.set("hidden", sorted(hidden))
            tg.edit(chat_id, message_id, HID_MSG, html=True,
                    kb=admin_kb(hidden, list_scripts()))
        elif data == "imgpdf_done":
            imgpdf_done(tg, chat_id, user_id, self.store)
        elif data.startswith("svc_"):
            self.service_tap(data, user_id, chat_id, message_id)
        else:
            tg.send(chat_id, "مش فاهم الطلب ده 🙏", kb=back_kb())

    # ---------------- خدمات ----------------
    def route_tel(self, data, chat_id, message_id):
        if data in ("tel_et", "tel_vf", "tel_or"):
            code = data.split("_")[1]
            carrier = TEL_CARRIERS[code]
            self.tg.edit(chat_id, message_id,
                         "📶 <b>%s</b>\n\nاختار القسم 👇" % carrier["name"],
                         html=True, kb=tel_carrier_kb(code, carrier["items"]))
            return
        page = TEL_PAGES.get(data)
        if page:
            self.tg.edit(chat_id, message_id, page, html=True, kb=back_kb())

    def set_state(self, user_id, chat_id, message_id, key, prompt=None):
        self.store.set("state:%s" % user_id, key, 600)
        self.tg.edit(chat_id, message_id, prompt or SERVICE_PROMPTS.get(key, ""),
                     html=True, kb=cancel_state_kb())

    def service_tap(self, data, user_id, chat_id, message_id):
        key = data[4:]
        if key in SERVICE_PROMPTS and key not in ("tiktok", "fb", "ytdl"):
            self.set_state(user_id, chat_id, message_id, key)
            return
        tg = self.tg
        if key == "fx":
            svc_fx(tg, chat_id, message_id)
        elif key == "crypto":
            svc_crypto(tg, chat_id, message_id)
        elif key == "news":
            svc_news(tg, chat_id, message_id)
        elif key == "ayah":
            svc_ayah(tg, chat_id, message_id)
        elif key == "azkar":
            tg.edit(chat_id, message_id, AZKAR_MSG, html=True, kb=svc_back_kb())
        elif key == "ramadan":
            svc_ramadan(tg, chat_id, message_id)
        elif key == "id":
            tg.edit(chat_id, message_id,
                    "🆔 <b>الايدي بتاعك:</b> <code>%s</code>" % user_id,
                    html=True, kb=svc_back_kb())
        elif key == "wall":
            svc_wallpaper(tg, chat_id)
        elif key == "football":
            svc_football(tg, chat_id, message_id)
        elif key == "imgpdf":
            imgpdf_start(tg, chat_id, message_id, user_id, self.store)
        else:
            tg.edit(chat_id, message_id, "الخدمة دي مش متاحة دلوقتي 🙏", kb=svc_back_kb())

    def run_service_input(self, chat_id, key, text):
        if self.is_hidden(state_feature(key)):
            self.tg.send(chat_id, "الخدمة دي مش متاحة حاليًا 🙏")
            return
        tg = self.tg
        try:
            if key == "weather":
                svc_weather(tg, chat_id, text)
            elif key == "wiki":
                svc_wiki(tg, chat_id, text)
            elif key == "tr":
                svc_translate(tg, chat_id, text)
            elif key == "short":
                svc_short(tg, chat_id, text)
            elif key == "qr":
                svc_qr(tg, chat_id, text)
            elif key == "age":
                age(tg, chat_id, text)
            elif key == "wa":
                whatsapp(tg, chat_id, text)
            elif key == "aiimg":
                svc_ai_image(tg, chat_id, text)
            elif key == "dns":
                svc_dns(tg, chat_id, text)
            elif key == "yt":
                svc_youtube(tg, chat_id, text)
            elif key == "pray":
                svc_pray(tg, chat_id, text)
            elif key == "quran_audio":
                svc_quran_audio(tg, chat_id, text)
            elif key == "tts":
                tts(tg, chat_id, text)
            elif key == "article":
                svc_article(tg, chat_id, text)
            elif key == "cv":
                svc_convert(tg, chat_id, text)
            elif key == "drug":
                drug(tg, chat_id, text)
            elif key == "tginfo":
                svc_tg_info(tg, chat_id, text)
            elif key == "emailcheck":
                svc_email_check(tg, chat_id, text)
            elif key in ("quiz", "quiz_th", "quiz_bac"):
                quiz(tg, chat_id, text, key)
            elif key in ("sum_th", "sum_bac"):
                sum_calc(tg, chat_id, text, "th" if key == "sum_th" else "bac")
            elif key in ("flash_th", "flash_bac"):
                flash(tg, chat_id, text, key, self.store)
            elif key in ("plan_th", "plan_bac"):
                plan(tg, chat_id, text, key)
            elif key == "spell":
                spell(tg, chat_id, text)
            elif key == "calc":
                calc(tg, chat_id, text)
            elif key == "units":
                units(tg, chat_id, text)
            else:
                tg.send(chat_id, "الخدمة دي خلصت، اختار من القائمة 🙂")
        except Exception as error:  # noqa: BLE001
            print("[service %s] %s" % (key, error), flush=True)
            tg.send(chat_id, "مقدرتش أنفذ الخدمة دي دلوقتي، جرب تاني 🙏", kb=svc_back_kb())

    # ---------------- السكريبتات ----------------
    def run_script(self, chat_id, name, user_id=0):
        source = read_script(name)
        if source is None:
            self.tg.send(chat_id, "مفيش سكريبت بالاسم ده 🙏",
                         kb=scripts_kb(list_scripts(), admin=is_admin(user_id)))
            return
        started = self.runner.start(
            chat_id, name, source,
            ask_sender=lambda cid, text: self.tg.send(cid, esc(text), html=True),
            done=lambda nm, code, secs, body: self.tg.send(
                chat_id, result_card(nm, code, secs, body), html=True,
                kb=script_kb(nm)))
        if not started:
            self.tg.send(chat_id, "فيه سكريبت شغال دلوقتي. استنى يخلص أو ابعت /cancel.")

    def finish_script_add(self, chat_id, user_id, pending, text):
        if pending == "name":
            name = clean_name(text)
            if not name:
                self.tg.send(chat_id, "الاسم لازم حروف إنجليزي وأرقام و _ و - بس. جرب تاني 🙏")
                return
            self.store.set("script_add:%s" % user_id, "code:" + name, 900)
            self.tg.send(chat_id, "تمام، ابعت كود السكريبت دلوقتي (بايثون).")
            return
        if pending.startswith("code:"):
            name = pending[5:]
            self.store.delete("script_add:%s" % user_id)
            try:
                compile(text, name + ".py", "exec")
            except SyntaxError as error:
                self.tg.send(chat_id, "الكود فيه خطأ في السطر %s: %s\nابعت الكود تاني."
                             % (error.lineno, esc(error.msg)), html=True)
                self.store.set("script_add:%s" % user_id, "code:" + name, 900)
                return
            write_script(name, text)
            self.tg.send(chat_id, "✅ اتضاف السكريبت <b>%s</b>" % esc(name), html=True,
                         kb=scripts_kb(list_scripts(), admin=True))
            return
        # الرسالة الأولى فيها الاسم + الكود مع بعض
        lines = text.splitlines()
        name = clean_name(lines[0])
        code = "\n".join(lines[1:])
        self.store.delete("script_add:%s" % user_id)
        if not name:
            self.tg.send(chat_id, "الاسم لازم حروف إنجليزي وأرقام و _ و - بس. جرب تاني 🙏")
            return
        if not code.strip():
            self.store.set("script_add:%s" % user_id, "code:" + name, 900)
            self.tg.send(chat_id, "تمام، ابعت كود السكريبت دلوقتي.")
            return
        try:
            compile(code, name + ".py", "exec")
        except SyntaxError as error:
            self.tg.send(chat_id, "الكود فيه خطأ في السطر %s: %s"
                         % (error.lineno, esc(error.msg)), html=True)
            return
        write_script(name, code)
        self.tg.send(chat_id, "✅ اتضاف السكريبت <b>%s</b>" % esc(name), html=True,
                     kb=scripts_kb(list_scripts(), admin=True))

    # ---------------- المساعد + التحويل ----------------
    def ask_chat(self, user_id, text):
        history = []
        saved = self.store.get("chat:%s" % user_id) or []
        if isinstance(saved, list):
            history = [item for item in saved if isinstance(item, dict)][-12:]
        reply = ask(text, None, history)
        history.append({"role": "user", "parts": [{"text": text[:6000]}]})
        history.append({"role": "model", "parts": [{"text": reply[:6000]}]})
        history = history[-12:]
        while len(history) > 2 and len(str(history)) > 18000:
            history = history[2:]
        self.store.set("chat:%s" % user_id, history, 86400)
        return reply

    def relay_to_owner(self, sender, text):
        if not OWNER_ID:
            return
        name = sender.get("first_name") or "مستخدم"
        username = " (@" + sender["username"] + ")" if sender.get("username") else ""
        body = "\n".join([
            "📩 <b>رسالة من مستخدم</b>",
            "👤 " + name + username,
            "🆔 id: " + str(sender["id"]),
            "",
            esc(text),
            "",
            "<i>رد على الرسالة دي وهوصل ردك ليه على طول.</i>",
        ])
        sent = self.tg.call("sendMessage", {
            "chat_id": OWNER_ID, "text": body, "parse_mode": "HTML",
            "reply_markup": {"force_reply": True},
        })
        message_id = (sent.get("result") or {}).get("message_id")
        if message_id:
            self.store.set("relay:%s" % message_id, sender["id"], 604800)

    def send_menu(self, chat_id):
        self.tg.send(chat_id, WELCOME, html=True, kb=main_kb(self.hidden()))


def hidden_feature(data):
    aliases = {"mail_check": "svc_mail", "mail_new": "svc_mail",
               "imgpdf_done": "svc_imgpdf", "flash_show": "stu_flash"}
    if data in aliases:
        return aliases[data]
    if data.startswith("dlq:"):
        return "svc_" + data.split(":")[1]
    if re.match(r"^(sum|flash|plan)_(th|bac)$", data):
        return "stu_" + data.split("_")[0]
    return re.sub(r"_(th|bac)$", "", data)


def state_feature(key):
    if key.startswith("sub_"):
        return key
    if key in ("pdf_summary", "transcribe"):
        return key
    if key.startswith("quiz"):
        return "quiz"
    if re.match(r"^(sum|flash|plan)_(th|bac)$", key):
        return "stu_" + key.split("_")[0]
    if key in ("spell", "calc", "units", "fact", "tip"):
        return "stu_" + key
    return "svc_" + key


# ==================================================================
# app.py — السيرفر + main
# ==================================================================
import datetime
import json
import os
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


TOKEN = (os.environ.get("BOT_TOKEN") or "").strip()
SECRET = (os.environ.get("WEBHOOK_SECRET") or "").strip()
PUBLIC_URL = (os.environ.get("PUBLIC_URL") or os.environ.get("RENDER_EXTERNAL_URL") or "").rstrip("/")
PORT = int(os.environ.get("PORT") or 8080)
STARTED = time.time()

BOT = Bot(TOKEN) if TOKEN else None


def webhook_url():
    return "%s/webhook/%s" % (PUBLIC_URL, SECRET)


def setup_webhook():
    if not BOT:
        return {"ok": False, "error": "no BOT_TOKEN"}
    if not (PUBLIC_URL and SECRET):
        return {"ok": False, "error": "PUBLIC_URL or WEBHOOK_SECRET missing"}
    return BOT.tg.set_webhook(webhook_url(), SECRET)


class Handler(BaseHTTPRequestHandler):
    server_version = "MidoBot/2.0"

    def log_message(self, fmt, *args):  # هدوء اللوج
        return

    def _reply(self, code, body, content_type="text/plain; charset=utf-8"):
        payload = body.encode("utf-8") if isinstance(body, str) else body
        self.send_response(code)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        try:
            self.wfile.write(payload)
        except Exception:  # noqa: BLE001
            pass

    def _json(self, code, obj):
        self._reply(code, json.dumps(obj, ensure_ascii=False), "application/json; charset=utf-8")

    def do_GET(self):
        path = self.path.split("?")[0].rstrip("/") or "/"
        if path == "/":
            self._reply(200, "Bot is running")
            return
        if path == "/health":
            info = {}
            if BOT:
                try:
                    info = BOT.tg.webhook_info().get("result") or {}
                except Exception:  # noqa: BLE001
                    info = {}
            self._json(200, {
                "ok": bool(BOT),
                "bot": (BOT.tg.me().get("username") if BOT else None),
                "uptime_seconds": int(time.time() - STARTED),
                "webhook_url": info.get("url"),
                "pending_updates": info.get("pending_update_count"),
                "last_error": info.get("last_error_message"),
                "scripts": len(list_scripts()),
                "ai_keys": have_keys(),
            })
            return
        if SECRET and path == "/setup/" + SECRET:
            self._json(200, setup_webhook())
            return
        if SECRET and path == "/selftest/" + SECRET:
            self._json(200, self.selftest())
            return
        if SECRET and path == "/status/" + SECRET:
            self._json(200, BOT.tg.webhook_info() if BOT else {"ok": False})
            return
        self._reply(404, "Not found")

    def selftest(self):
        report = {"ai": None, "services": {}, "scripts": 0}
        try:
            report["ai"] = ask("قول كلمة: تمام", "رد بكلمة واحدة بس.")[:80]
        except Exception as error:  # noqa: BLE001
            report["ai"] = "ERROR: " + str(error)[:200]
        checks = {
            "weather": lambda: get_json(
                "https://geocoding-api.open-meteo.com/v1/search?name=Cairo&count=1")["results"][0]["name"],
            "fx": lambda: get_json("https://open.er-api.com/v6/latest/USD")["rates"]["EGP"],
            "quran": lambda: get_json(
                "https://api.alquran.cloud/v1/ayah/random/quran-uthmani")["data"]["numberInSurah"],
            "prayer": lambda: get_json(
                "https://api.aladhan.com/v1/timingsByCity?city=Cairo&country=Egypt&method=5"
            )["data"]["timings"]["Fajr"],
        }
        for name, check in checks.items():
            try:
                report["services"][name] = "ok: %s" % check()
            except Exception as error:  # noqa: BLE001
                report["services"][name] = "ERROR: " + str(error)[:120]
        try:
            report["scripts"] = len(list_scripts())
        except Exception:  # noqa: BLE001
            pass
        return report

    def do_POST(self):
        path = self.path.split("?")[0].rstrip("/")
        if not (SECRET and path == "/webhook/" + SECRET):
            self._reply(404, "Not found")
            return
        header = self.headers.get("X-Telegram-Bot-Api-Secret-Token") or ""
        if header != SECRET:
            self._reply(403, "Forbidden")
            return
        try:
            length = int(self.headers.get("Content-Length") or 0)
            raw = self.rfile.read(length) if length else b"{}"
            update = json.loads(raw.decode("utf-8", "replace"))
        except Exception:  # noqa: BLE001
            self._reply(200, "ok")
            return
        if BOT:
            threading.Thread(target=BOT.handle_update, args=(update,), daemon=True).start()
        self._reply(200, "ok")


def poll_forever():
    """وضع التشغيل المحلي للتجربة: long polling بدل الويبهوك."""
    print("[app] polling mode", flush=True)
    offset = 0
    while True:
        payload = BOT.tg.call("getUpdates", {"offset": offset, "timeout": 25,
                                             "allowed_updates": ["message", "callback_query"]},
                              timeout=40)
        for update in payload.get("result") or []:
            offset = update["update_id"] + 1
            BOT.handle_update(update)
        if not payload.get("ok"):
            time.sleep(3)


KEEP_WARM_MINUTES = 10
KEEP_WARM_FIRST_HOUR = 6
KEEP_WARM_LAST_HOUR = 1


def _in_warm_window(hour):
    """الساعات اللي أحمد بيستخدم فيها البوت: من ٦ الصبح لـ ٢ بالليل بتوقيت القاهرة."""
    if KEEP_WARM_FIRST_HOUR <= KEEP_WARM_LAST_HOUR:
        return KEEP_WARM_FIRST_HOUR <= hour <= KEEP_WARM_LAST_HOUR
    return hour >= KEEP_WARM_FIRST_HOUR or hour <= KEEP_WARM_LAST_HOUR


def keep_warm_forever():
    """بينبّه الخدمة على نفسها كل شوية عشان Render ما ينامش في وقت الاستخدام.

    Render بينيم الخدمة المجانية بعد ١٥ دقيقة من غير طلبات داخلة، والطلب على
    الرابط العام بيعتبره طلب داخل. مفيش أي فلوس ولا خدمة برّه.
    """
    url = (PUBLIC_URL or "").rstrip("/")
    if not url:
        print("[keepalive] PUBLIC_URL missing, self-ping off", flush=True)
        return
    try:
        from zoneinfo import ZoneInfo
        cairo = ZoneInfo("Africa/Cairo")
    except Exception:  # noqa: BLE001
        cairo = None
    target = url + "/health"
    time.sleep(90)
    while True:
        try:
            hour = datetime.datetime.now(cairo).hour if cairo else 12
            if _in_warm_window(hour):
                request = urllib.request.Request(target, headers={"User-Agent": "mido-keepalive"})
                with urllib.request.urlopen(request, timeout=60) as response:
                    print("[keepalive] ping %s -> %s" % (target, response.status), flush=True)
            else:
                print("[keepalive] outside window (hour %s), sleeping" % hour, flush=True)
        except Exception as error:  # noqa: BLE001
            print("[keepalive] ping failed: %s" % error, flush=True)
        time.sleep(KEEP_WARM_MINUTES * 60)


def main():
    if not TOKEN:
        print("[app] BOT_TOKEN missing — HTTP server starts, Telegram disabled", flush=True)
    else:
        print("[app] starting as @%s" % BOT.tg.me().get("username"), flush=True)
    print("[app] ai keys: %s | admins: %s" % (have_keys(),
                                              sorted(ADMIN_IDS)), flush=True)
    if os.environ.get("SET_WEBHOOK") == "1":
        result = setup_webhook()
        print("[app] set webhook: %s" % json.dumps(result, ensure_ascii=False)[:300], flush=True)
    if os.environ.get("MODE") == "poll":
        poll_forever()
        return
    threading.Thread(target=keep_warm_forever, daemon=True).start()
    server = ThreadingHTTPServer(("0.0.0.0", PORT), Handler)
    server.daemon_threads = True
    print("[app] listening on %s" % PORT, flush=True)
    server.serve_forever()


if __name__ == "__main__":
    main()
