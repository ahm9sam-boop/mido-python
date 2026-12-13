# -*- coding: utf-8 -*-
"""ميدو — بوت تيليجرام واحد (نسخة بايثون).

نسخة مدمجة: قسم الطالب + الخدمات + الإسلاميات + المساعد الذكي + بوت السكريبتات.
مبنية على كود ميدو الأصلي (Cloudflare Worker) ومشغّل السكريبتات من بوت السيرفر،
بدون أي مكتبات خارجية — standard library بس.

التشغيل:
    BOT_TOKEN=... OWNER_ID=... WEBHOOK_SECRET=... PUBLIC_URL=https://... python3 mido_bot.py
أو للتجربة المحلية:
    BOT_TOKEN=... MODE=poll python3 mido_bot.py
"""


# ==================================================================
# texts.py
# ==================================================================
WELCOME = "\n".join([
    "<b>أهلًا بيك 👋</b>",
    "أنا <b>ميدو</b> ✨ مساعدك الذكي.",
    "جاهز أساعدك، أشرحلك، وأجاوبك في أي وقت.",
    "",
    "اختار قسم من الأزرار اللي تحت، أو اكتب سؤالك على طول 👇",
])

HELP_MSG = "\n".join([
    "<b>ℹ️ مساعدة</b>",
    "",
    "<b>🤖 مساعد ذكي</b>",
    "اكتب سؤالك عادي وأنا أشرح وأوضح لك بالعامية.",
    "",
    "<b>📝 امتحانات تدريبية وحلولها</b>",
    "قولي المادة أو الموضوع وأعملك امتحان تدريبي بإجاباته للمذاكرة.",
    "",
    "<b>🧰 خدمات أخرى</b>",
    "طقس، عملات، ترجمة، ويكيبيديا، قرآن وأذكار، QR، صور AI وغيرهم كتير.",
    "",
    "<b>🆕 محادثة جديدة</b>",
    "بيمسح سياق الكلام القديم ونبدأ صفحة جديدة. السياق قصير وبيتمسح تلقائيًا بعد 24 ساعة من آخر رسالة.",
    "",
    "<b>👤 تواصل مع المالك</b>",
    "رسالتك بتوصل لأحمد بنفسه وبيرد عليك هنا.",
    "",
    "<b>ملحوظة:</b> بساعدك تفهم، لكن مش بحل امتحانات أو واجبات جاهزة 🙂",
])

CONTACT_PROMPT = "\n".join([
    "👤 <b>تواصل مع المالك</b>",
    "",
    "اكتب رسالتك في رسالة واحدة دلوقتي وهبعتها لأحمد بنفسه، ورده هييجيلك هنا.",
    "لو غيّرت رأيك دوس إلغاء.",
])

AI_MSG = "\n".join([
    "🤖 <b>مساعد ذكي</b>",
    "بفتكر آخر جزء من محادثتك لمدة لحد 24 ساعة من آخر رسالة، وزر محادثة جديدة بيمسح السياق ده.",
    "",
    "دي نفس المحادثة دي 🙂 اكتب أي سؤال على طول وأنا هجاوبك.",
    "أقدر كمان أشرحلك دروس، أترجملك، ألخصلك، وأنسقلك أكواد.",
    "جرب مثلًا: «اشرحلي الجاذبية ببساطة» أو «راجع الكود ده».",
])

QUIZ_ASK = "\n".join([
    "📝 <b>امتحانات تدريبية وحلولها</b>",
    "",
    "قولي المادة أو الموضوع اللي عايز تتدرب عليه.",
    "مثال: «رياضيات تفاضل» أو «تاريخ الحملة الفرنسية».",
    "",
    "هعملك ٥ أسئلة اختيار من متعدد بإجاباتها وشرحها 💪",
])

SVC_MENU_MSG = "\n".join([
    "🧰 <b>خدمات أخرى</b>",
    "",
    "اختار الخدمة اللي تحبها 👇",
])

AZKAR_MSG = "\n".join([
    "📿 <b>أذكار</b>",
    "",
    "🌅 <b>أذكار الصباح</b>",
    "• أصبحنا وأصبح الملك لله، والحمد لله، لا إله إلا الله وحده لا شريك له.",
    "• اللهم بك أصبحنا وبك أمسينا وبك نحيا وبك نموت وإليك النشور.",
    "• سبحان الله وبحمده (١٠٠ مرة).",
    "",
    "🌙 <b>أذكار المساء</b>",
    "• أمسينا وأمسى الملك لله، والحمد لله، لا إله إلا الله وحده لا شريك له.",
    "• اللهم بك أمسينا وبك أصبحنا وبك نحيا وبك نموت وإليك المصير.",
    "• أعوذ بكلمات الله التامات من شر ما خلق (٣ مرات).",
    "",
    "تقبل الله منا ومنك 🤲",
])

HID_MSG = ("🗑 <b>إدارة الأقسام والخدمات</b>\n\n✅ = ظاهر · 🚫 = مخفي\n"
           "دوس على أي عنصر عشان تشيله أو ترجعه. الإزالة بتخفيه من قوائم كل المستخدمين، "
           "وتقدر ترجعه في أي وقت من هنا.")

SCRIPTS_MSG = "\n".join([
    "🤖 <b>بوت السكريبتات</b>",
    "",
    "اختار السكريبت اللي عايز تشغله 👇",
])

TEL_ROOT_MSG = ("📶 <b>النت اتصالات فودافون اورانج</b>\n\nاختار شبكتك 👇\n\n"
                "<i>القسم ده دليل بالأكواد الرسمية بس: البوت مبينفذش أي عملية على خطك، "
                "انت اللي بتطلب الكود من شريحتك.</i>")

SERVICE_PROMPTS = {
    "weather": "🌤 <b>حالة الطقس</b>\n\nابعت اسم المدينة (عربي أو إنجليزي):",
    "wiki": "📖 <b>ويكيبيديا</b>\n\nابعت اللي عايز تدور عليه:",
    "tr": "🌐 <b>ترجمة</b>\n\nابعت النص اللي عايز تترجمه.\nالعربي بيترجم للإنجليزي والعكس تلقائيًا:",
    "short": "🔗 <b>اختصار رابط</b>\n\nابعت الرابط الطويل:",
    "qr": "🔳 <b>إنشاء QR</b>\n\nابعت النص أو الرابط اللي عايزه في الكود:",
    "age": "🧮 <b>حساب العمر</b>\n\nابعت تاريخ ميلادك بالشكل ده: ١٥/٦/٢٠٠٧ أو 2007-06-15",
    "wa": "📱 <b>رابط واتساب</b>\n\nابعت الرقم بالكود الدولي، مثال: 201221043832",
    "aiimg": "🎨 <b>صورة بالذكاء الاصطناعي</b>\n\nاوصف الصورة اللي عايزها (إنجليزي بيطلع أدق):",
    "dns": "🌍 <b>معلومات دومين</b>\n\nابعت اسم الدومين، مثال: google.com",
    "yt": "▶️ <b>معلومات يوتيوب</b>\n\nابعت لينك الفيديو:",
    "quiz": "📝 قولي المادة أو الموضوع:",
    "pray": "🕌 <b>مواقيت الصلاة</b>\n\nابعت اسم مدينتك (عربي أو إنجليزي):",
    "quran_audio": "🎧 <b>الاستماع للقرآن</b>\n\nابعت رقم السورة (من 1 لـ 114):",
    "tts": "🔊 <b>نص لصوت</b>\n\nابعت النص اللي عايز تسمعه (لحد 250 حرف):",
    "tiktok": "⬇️ <b>تحميل تيك توك</b>\n\nابعت لينك الفيديو من تيك توك:",
    "fb": "⬇️ <b>تحميل فيسبوك</b>\n\nابعت لينك الفيديو من فيسبوك (الفيديوهات العامة بس):",
    "ytdl": "⬇️ <b>تحميل يوتيوب</b>\n\nابعت لينك الفيديو من يوتيوب:",
    "article": "🧾 <b>استخراج نص مقال</b>\n\nابعت لينك المقال:",
    "cv": "💱 <b>تحويل عملة</b>\n\nابعت المبلغ والعملة، مثال: 100 USD أو 50 يورو:",
    "drug": "💊 <b>معلومات دواء</b>\n\nابعت اسم الدواء:\n(معلومات عامة فقط، مش بديل عن الطبيب أو الصيدلي)",
    "tginfo": "📱 <b>معلومات قناة تليجرام</b>\n\nابعت يوزر القناة أو الجروب العام، مثال: @durov",
    "emailcheck": "✉️ <b>فحص بريد إلكتروني</b>\n\nابعت عنوان البريد اللي عايز تفحصه:",
}

TEL_CARRIERS = {
    "et": {"name": "اتصالات e&", "items": [
        ["bal", "💰 الرصيد والاستعلام"], ["chg", "💳 الشحن وسلفني"],
        ["net", "🌐 باقات النت"], ["gift", "🎁 الهدايا والعروض"],
        ["care", "📞 خدمة العملاء و My Etisalat"]]},
    "vf": {"name": "فودافون", "items": [
        ["bal", "💰 الرصيد والاستعلام"], ["chg", "💳 الشحن وتحويل الرصيد"],
        ["net", "🌐 باقات النت والعروض"], ["gift", "🎁 الهدايا والكوبونات"],
        ["care", "📞 خدمة العملاء وأنا فودافون"]]},
    "or": {"name": "اورانج", "items": [
        ["bal", "💰 الرصيد والاستعلام"], ["chg", "💳 الشحن وتحويل الرصيد"],
        ["net", "🌐 باقات الجيجا والنت"], ["gift", "🎁 هدايا اورانج"],
        ["care", "📞 خدمة العملاء و My Orange"]]},
}

TEL_PAGES = {
    "tel_et_bal": "📶 <b>اتصالات e& — الرصيد والاستعلام</b>\n\n• معرفة الرصيد: <code>*888#</code> أو <code>*555#</code>\n• معرفة استهلاك النت: <code>*566#</code> واختار 5\n• معرفة نظام خطك: كلم <code>555</code>\n\n📱 اطلب الكود من شريحة اتصالات بنفسك.",
    "tel_et_chg": "📶 <b>اتصالات e& — الشحن وسلفني</b>\n\n• شحن كارت: اطلب <code>*556*</code> وبعدين رقم الكارت وبعدين #\n• سلفني شكرًا (رصيد طوارئ لحد 12 جنيه): <code>*911#</code>",
    "tel_et_net": "📶 <b>اتصالات e& — باقات النت</b>\n\n• باقة 10 جنيه: <code>*556*112#</code>\n• باقة 15 جنيه: <code>*556*1133#</code>\n• باقة 25 جنيه: <code>*556*11344#</code>\n• باقة 50 جنيه: <code>*556*11345#</code>\n• تجديد الباقة قبل انتهائها: <code>*556*121#</code>",
    "tel_et_gift": "📶 <b>اتصالات e& — الهدايا والعروض</b>\n\nالهدايا اليومية (ميجا يوتيوب/سوشيال) وعرض ضعف الباقة بيتجددوا كل فترة وملهمش كود ثابت:\n• افتح تطبيق My Etisalat ← قسم الهدايا 🎁\n• أو شوف العروض الحالية: https://www.etisalat.eg\n\n📌 خد بالك: أي حد بيعدك بهدية مضمونة كل يوم مش بيقول الحقيقة.",
    "tel_et_care": "📶 <b>اتصالات e& — خدمة العملاء و My Etisalat</b>\n\n• خدمة العملاء: <code>333</code>\n• تطبيق My Etisalat: حمّله من جوجل بلاي أو آب ستور وسجّل برقمك، هيوصلك كود تفعيل SMS.\n• إنشاء أو حذف حساب ماي اتصالات بيتم من داخل التطبيق (الإعدادات).\n• الموقع الرسمي: https://www.etisalat.eg",
    "tel_vf_bal": "🔴 <b>فودافون — الرصيد والاستعلام</b>\n\n• معرفة الرصيد: <code>*868*1#</code>\n• معرفة استهلاك النت: <code>*111*3#</code>\n• رصيد محفظة فودافون كاش: <code>*9#</code> واختار رصيد المحفظة",
    "tel_vf_chg": "🔴 <b>فودافون — الشحن وتحويل الرصيد</b>\n\n• شحن كارت: اطلب <code>*858*</code> وبعدين رقم الكارت وبعدين #\n• تحويل رصيد: <code>*868*2*</code>رقم الموبايل<code>*</code>المبلغ<code>#</code>\n• سلف رصيد: <code>*868*5#</code>",
    "tel_vf_net": "🔴 <b>فودافون — باقات النت والعروض</b>\n\n• باقات المكالمات: <code>*888*2#</code>\n• باقات النت: <code>*888*4#</code>\n• يومية 10 جنيه (2 جيجا): <code>*888*4*10#</code>\n• أسبوعية 30 جنيه (8 جيجا): <code>*888*4*30#</code>\n• عرض الشهر التاني والعروض الموسمية: من تطبيق أنا فودافون",
    "tel_vf_gift": "🔴 <b>فودافون — الهدايا والكوبونات</b>\n\n• خربش كوبونات والهدايا العشوائية وعروض 365: كلها من تطبيق أنا فودافون ← قسم الهدايا 🎁\n\n📌 مفيش كود ثابت للهدايا، واللي يقولك غير كده بيهبد.",
    "tel_vf_care": "🔴 <b>فودافون — خدمة العملاء وأنا فودافون</b>\n\n• خدمة العملاء: <code>888</code> أو <code>16888</code>\n• سجل المكالمات وبيانات الخط والتقرير الشامل وتغيير باسورد التطبيق: من تطبيق أنا فودافون ← حسابي/الإعدادات\n• الموقع الرسمي: https://web.vodafone.com.eg/ar",
    "tel_or_bal": "🟠 <b>اورانج — الرصيد والاستعلام</b>\n\n• معرفة الرصيد: <code>#100#</code>\n• معرفة استهلاك النت: <code>#136#</code>",
    "tel_or_chg": "🟠 <b>اورانج — الشحن وتحويل الرصيد</b>\n\n• شحن كارت: <code>*102*</code>رقم الكارت<code>#</code>\n• شحن لرقم تاني: <code>*102*1*</code>رقم الكارت<code>*</code>رقم الموبايل<code>#</code>\n• تحويل رصيد: <code>*101*2*</code>رقم الموبايل<code>*</code>المبلغ<code>#</code>",
    "tel_or_net": "🟠 <b>اورانج — باقات الجيجا والنت</b>\n\n• تفعيل باقات النت: <code>#100#</code> واختار باقات الانترنت\n• أو من تطبيق My Orange ← الباقات",
    "tel_or_gift": "🟠 <b>اورانج — الهدايا</b>\n\n• هدايا اورانج وعروض الجيجا المجانية: من تطبيق My Orange ← قسم العروض 🎁\n\n📌 الهدايا بتتجدد كل فترة، مفيش كود ثابت ليها.",
    "tel_or_care": "🟠 <b>اورانج — خدمة العملاء و My Orange</b>\n\n• خدمة العملاء: <code>110</code> (أفراد) أو <code>16110</code> (أعمال)\n• الموقع الرسمي: https://www.orange.eg",
}

FACTS = [
    "الأخطبوط عنده 3 قلوب ودمه أزرق.",
    "العسل مبيعفسدش أبدًا، لقوا عسل صالح للأكل في مقابر الفراعنة عمره آلاف السنين.",
    "المخ بيستهلك حوالي 20% من طاقة الجسم رغم إنه 2% بس من وزنه.",
    "البرق أسخن من سطح الشمس بحوالي 5 مرات.",
    "سرعة الضوء حوالي 300 ألف كيلومتر في الثانية، الضوء بيوصلنا من الشمس في 8 دقايق.",
    "جسم الإنسان فيه حوالي 37 تريليون خلية.",
    "الحلزون ممكن ينام 3 سنين متواصلة.",
    "الحرف E هو أكتر حرف مستخدم في اللغة الإنجليزية.",
    "الدلافين بتنام بنص مخ بس عشان تفضل متنبهة.",
    "القمر بيبعد عن الأرض حوالي 3.8 سم كل سنة.",
    "الموز فاكهة بتتصنف نبات عشبي مش شجرة.",
    "نسبة المياه العذبة على الأرض حوالي 2.5% بس من كل المياه.",
]

TIPS = [
    "ذاكر في فترات قصيرة (25 دقيقة) وبعدها ريح 5 دقايق، أحسن من ساعات متواصلة.",
    "اشرح اللي ذاكرته لحد تاني بصوت عالي، لو عرفت تشرحه يبقى فهمته فعلًا.",
    "المراجعة قبل النوم بتثبت المعلومة أكتر.",
    "اكتب النقاط المهمة بإيدك، الكتابة بتثبت الذاكرة أكتر من القراية بس.",
    "حل امتحانات سابقة بتوقيت حقيقي عشان تتعود على ضغط الوقت.",
    "سيب موبايلك في أوضة تانية وقت المذاكرة.",
    "ابدأ بالمادة الأصعب وانت في أول نشاطك.",
    "راجع المعلومة بعد يوم وبعد أسبوع وبعد شهر، النسيان بيتهزم بالتكرار المتباعد.",
    "اشرب مياه كفاية، الجفاف الخفيف بيقلل التركيز.",
    "نوم 7-8 ساعات مش رفاهية، المخ بيرتب المعلومات وانت نايم.",
    "قسّم المنهج لأجزاء صغيرة وحدد لكل جزء معاد، الإنجازات الصغيرة بتشجع.",
    "متلخصش من غير ما تكون قريت وفهمت الأول، التلخيص مراجعة مش بديل.",
]

SURAH_NAMES = [
    "الفاتحة", "البقرة", "آل عمران", "النساء", "المائدة", "الأنعام", "الأعراف", "الأنفال",
    "التوبة", "يونس", "هود", "يوسف", "الرعد", "إبراهيم", "الحجر", "النحل", "الإسراء", "الكهف",
    "مريم", "طه", "الأنبياء", "الحج", "المؤمنون", "النور", "الفرقان", "الشعراء", "النمل",
    "القصص", "العنكبوت", "الروم", "لقمان", "السجدة", "الأحزاب", "سبأ", "فاطر", "يس", "الصافات",
    "ص", "الزمر", "غافر", "فصلت", "الشورى", "الزخرف", "الدخان", "الجاثية", "الأحقاف", "محمد",
    "الفتح", "الحجرات", "ق", "الذاريات", "الطور", "النجم", "القمر", "الرحمن", "الواقعة",
    "الحديد", "المجادلة", "الحشر", "الممتحنة", "الصف", "الجمعة", "المنافقون", "التغابن",
    "الطلاق", "التحريم", "الملك", "القلم", "الحاقة", "المعارج", "نوح", "الجن", "المزمل",
    "المدثر", "القيامة", "الإنسان", "المرسلات", "النبأ", "النازعات", "عبس", "التكوير",
    "الانفطار", "المطففين", "الانشقاق", "البروج", "الطارق", "الأعلى", "الغاشية", "الفجر",
    "البلد", "الشمس", "الليل", "الضحى", "الشرح", "التين", "العلق", "القدر", "البينة",
    "الزلزلة", "العاديات", "القارعة", "التكاثر", "العصر", "الهمزة", "الفيل", "قريش",
    "الماعون", "الكوثر", "الكافرون", "النصر", "المسد", "الإخلاص", "الفلق", "الناس",
]

WMO = {
    0: "صافي ☀️", 1: "صافي غالبًا 🌤", 2: "غائم جزئيًا ⛅", 3: "غائم ☁️",
    45: "ضباب 🌫", 48: "ضباب متجمد 🌫",
    51: "رذاذ خفيف 🌦", 53: "رذاذ 🌦", 55: "رذاذ كثيف 🌧",
    61: "مطر خفيف 🌦", 63: "مطر 🌧", 65: "مطر غزير 🌧",
    66: "مطر متجمد 🌧", 67: "مطر متجمد غزير 🌧",
    71: "ثلج خفيف 🌨", 73: "ثلج 🌨", 75: "ثلج كثيف ❄️", 77: "حبيبات ثلج ❄️",
    80: "زخات مطر خفيفة 🌦", 81: "زخات مطر 🌧", 82: "زخات مطر غزيرة ⛈",
    85: "زخات ثلج 🌨", 86: "زخات ثلج كثيفة ❄️",
    95: "عاصفة رعدية ⛈", 96: "عاصفة رعدية مع برد ⛈", 99: "عاصفة رعدية قوية ⛈",
}


# ==================================================================
# keyboards.py
# ==================================================================
def reply_kb():
    return {"keyboard": [[{"text": "☰ القائمة"}]], "resize_keyboard": True,
            "is_persistent": True}


def _btn(text, data=None, url=None):
    button = {"text": text}
    if data is not None:
        button["callback_data"] = data
    if url is not None:
        button["url"] = url
    return button


def back_kb():
    return {"inline_keyboard": [[_btn("🔙 رجوع للقائمة", "menu")]]}


def stu_back_kb():
    return {"inline_keyboard": [[_btn("🎓 قسم الطالب", "stu")], [_btn("🔙 رجوع للقائمة", "menu")]]}


def svc_back_kb():
    return {"inline_keyboard": [[_btn("🧰 خدمات أخرى", "svc")], [_btn("🔙 رجوع للقائمة", "menu")]]}


def cancel_state_kb():
    return {"inline_keyboard": [[_btn("❌ إلغاء", "cancel_state")], [_btn("🔙 رجوع للقائمة", "menu")]]}


def contact_kb():
    return {"inline_keyboard": [[_btn("❌ إلغاء", "cancel_contact")], [_btn("🔙 رجوع للقائمة", "menu")]]}


def track_kb(feature):
    return {"inline_keyboard": [
        [_btn("🇪🇬 ثانوية عامة", feature + "_th"), _btn("🇲🇦 باكالوريا", feature + "_bac")],
        [_btn("🔙 رجوع", "stu")],
    ]}


def isl_kb():
    return {"inline_keyboard": [
        [_btn("📖 آية قرآنية", "svc_ayah"), _btn("🎧 استمع لسورة", "svc_quran_audio")],
        [_btn("📿 أذكار", "svc_azkar"), _btn("🕌 مواقيت الصلاة", "svc_pray")],
        [_btn("🌙 عداد رمضان", "svc_ramadan"), _btn("🕌 نور الإسلام", url="https://ahm9sam-boop.github.io/noor-islam/")],
        [_btn("🔙 رجوع للقائمة", "menu")],
    ]}


def main_kb(hidden=None):
    hidden = set(hidden or ())
    hidden.add("noor")
    rows = []
    if "ai" not in hidden:
        rows.append([_btn("🤖 مساعد ذكي", "ai")])
    if "stu" not in hidden:
        rows.append([_btn("🎓 قسم الطالب", "stu")])
    if "svc" not in hidden:
        rows.append([_btn("🧰 خدمات أخرى", "svc")])
    if "scripts" not in hidden:
        rows.append([_btn("🤖 بوت السكريبتات", "scripts")])
    if "isl" not in hidden:
        rows.append([_btn("🕌 إسلاميات", "isl")])
    if "noor" not in hidden:
        rows.append([_btn("🕌 نور الإسلام", url="https://ahm9sam-boop.github.io/noor-islam/")])
    if "new" not in hidden:
        rows.append([_btn("🆕 محادثة جديدة", "new")])
    if "help" not in hidden:
        rows.append([_btn("ℹ️ مساعدة", "help")])
    if "contact" not in hidden:
        rows.append([_btn("👤 تواصل مع المالك", "contact")])
    return {"inline_keyboard": rows}


SERVICE_ROWS = [
    [("🌤 حالة الطقس", "svc_weather"), ("💱 أسعار العملات", "svc_fx")],
    [("🪙 العملات الرقمية", "svc_crypto"), ("📰 آخر الأخبار", "svc_news")],
    [("📖 ويكيبيديا", "svc_wiki"), ("🌐 ترجمة", "svc_tr")],
    [("🔗 اختصار رابط", "svc_short"), ("🔳 إنشاء QR", "svc_qr")],
    [("🧮 حساب العمر", "svc_age"), ("📱 رابط واتساب", "svc_wa")],
    [("📖 آية قرآنية", "svc_ayah"), ("📿 أذكار", "svc_azkar")],
    [("🌙 عداد رمضان", "svc_ramadan"), ("🆔 ايدي حسابك", "svc_id")],
    [("🎨 صورة بالذكاء الاصطناعي", "svc_aiimg"), ("🖼 خلفية عشوائية", "svc_wall")],
    [("🌍 معلومات دومين", "svc_dns"), ("▶️ معلومات يوتيوب", "svc_yt")],
    [("⚽ ماتشات النهاردة", "svc_football"), ("🕌 مواقيت الصلاة", "svc_pray")],
    [("🎧 استمع لسورة", "svc_quran_audio"), ("🔊 نص لصوت", "svc_tts")],
    [("📄 صور لـ PDF", "svc_imgpdf"), ("🧾 استخراج نص مقال", "svc_article")],
    [("💱 تحويل عملة", "svc_cv"), ("💊 معلومات دواء", "svc_drug")],
    [("📱 معلومات قناة تليجرام", "svc_tginfo"), ("✉️ فحص بريد إلكتروني", "svc_emailcheck")],
    [("📶 النت اتصالات فودافون اورانج", "tel")],
    [("🔙 رجوع للقائمة", "menu")],
]

SERVICES_ALWAYS_HIDDEN = {"svc_ayah", "svc_azkar", "svc_ramadan", "svc_pray",
                          "svc_quran_audio", "svc_tiktok", "svc_fb", "svc_ytdl"}

KEEP_ALWAYS = {"menu", "tel", "stu", "svc", "admin", "new", "help"}


def filter_rows(rows, hidden):
    hidden = set(hidden or ())
    out = []
    for row in rows:
        kept = [b for b in row
                if b.get("callback_data") in KEEP_ALWAYS
                or b.get("callback_data") not in hidden]
        if kept:
            out.append(kept)
    return {"inline_keyboard": out}


def services_kb(hidden=None):
    hidden = set(hidden or ()) | SERVICES_ALWAYS_HIDDEN
    rows = [[_btn(text, data) for text, data in row] for row in SERVICE_ROWS]
    return filter_rows(rows, hidden)


STUDENT_ROWS = [
    [("🎙 تفريغ صوت", "transcribe"), ("📚 تلخيص محاضرات", "pdf_summary")],
    [("🧮 حاسبة المجموع", "stu_sum"), ("⏳ عداد الامتحانات", "stu_countdown")],
    [("📇 مراجعة سريعة", "stu_flash"), ("🗓 جدول مذاكرة", "stu_plan")],
    [("✍️ تصحيح إملائي", "stu_spell"), ("🔢 حاسبة علمية", "stu_calc")],
    [("📏 تحويل وحدات", "stu_units"), ("💡 معلومة اليوم", "stu_fact")],
    [("📝 امتحانات تدريبية", "quiz")],
    [("📌 نصيحة مذاكرة", "stu_tip")],
    [("🔙 رجوع للقائمة", "menu")],
]


def student_kb(hidden=None):
    rows = [[_btn(text, data) for text, data in row] for row in STUDENT_ROWS]
    return filter_rows(rows, hidden)


def scripts_kb(names):
    rows = []
    current = []
    for name in names:
        current.append(_btn(name, "scr:" + name))
        if len(current) == 2:
            rows.append(current)
            current = []
    if current:
        rows.append(current)
    rows.append([_btn("➕ إضافة سكريبت", "scr_add")])
    rows.append([_btn("🔙 رجوع للقائمة", "menu")])
    return {"inline_keyboard": rows}


def script_kb(name, running=False):
    rows = []
    if running:
        rows.append([_btn("⛔ وقف السكريبت", "scr_stop")])
    rows.append([_btn("🗑 حذف", "scr_del:" + name)])
    rows.append([_btn("🔙 السكريبتات", "scripts")])
    return {"inline_keyboard": rows}


def tel_root_kb():
    return {"inline_keyboard": [
        [_btn("🟢 اتصالات e&", "tel_et"), _btn("🔴 فودافون", "tel_vf")],
        [_btn("🟠 اورانج", "tel_or")],
        [_btn("🔙 رجوع للقائمة", "menu")],
    ]}


def tel_carrier_kb(code, items):
    rows = [[_btn(label, "tel_%s_%s" % (code, item))] for item, label in items]
    rows.append([_btn("🔙 رجوع", "tel")])
    return {"inline_keyboard": rows}


def admin_kb(hidden, names):
    """لوحة الأدمن: إظهار/إخفاء الأقسام + إدارة السكريبتات."""
    rows = []
    for key, label in ADMIN_ITEMS:
        mark = "🚫" if key in hidden else "✅"
        rows.append([_btn("%s %s" % (mark, label), "adm_toggle:" + key)])
    rows.append([_btn("🤖 إدارة السكريبتات (%d)" % len(names), "scripts")])
    rows.append([_btn("🔙 رجوع للقائمة", "menu")])
    return {"inline_keyboard": rows}


ADMIN_ITEMS = [
    ("ai", "المساعد الذكي"),
    ("stu", "قسم الطالب"),
    ("svc", "خدمات أخرى"),
    ("scripts", "بوت السكريبتات"),
    ("isl", "إسلاميات"),
    ("new", "محادثة جديدة"),
    ("help", "مساعدة"),
    ("contact", "تواصل مع المالك"),
]


# ==================================================================
# ai.py
# ==================================================================
import json
import os
import urllib.error
import urllib.request

MODELS = ["gemini-3.5-flash", "gemini-3.1-flash-lite", "gemini-3.6-flash", "gemini-3.8-flash"]
ENDPOINT = "https://generativelanguage.googleapis.com/v1beta/models/%s:generateContent"

SYSTEM_PROMPT = (
    "انت مساعد ذكي ودود. بترد بالعامية المصرية بشكل طبيعي، "
    "ولو المستخدم كتب بلغة تانية بترد بنفس لغته. "
    "بتوضح وتشرح وتساعده يفهم، لكن مش بتحلله امتحانات أو واجبات جاهزة. "
    "ردودك مختصرة ومفيدة."
)

QUIZ_PROMPT = (
    "انت مدرّس شاطر بتعمل امتحانات تدريبية للمذاكرة. "
    "اعمل امتحان تدريبي قصير عن الموضوع اللي المستخدم طلبه: "
    "٥ أسئلة اختيار من متعدد بالعربية، وفي الآخر حط الإجابات الصح مع شرح قصير لكل إجابة. "
    "خلي الأسئلة متنوعة الصعوبة ومناسبة للمذاكرة."
)

SUMMARY_PROMPT = (
    "انت مساعد طالب مجتهد. المستخدم رفعلك نص محاضرة. "
    "لخصها بالعربية في نقاط منظمة: الأفكار الرئيسية، التفاصيل المهمة، والتعريفات لو فيه. "
    "خلي الملخص واضح ومرتب بعناوين صغيرة عشان المذاكرة."
)

TRANSCRIBE_PROMPT = (
    "فرّغ التسجيل ده نص حرفي. لو الكلام عربي اكتبه بالعربية، ولو بلغة تانية اكتب بيها. "
    "اكتب النص المفرغ بس من غير تعليقات. لو التسجيل مش واضح أو مفيش كلام، قول كده بصراحة."
)

DRUG_PROMPT = (
    "انت صيدلي بيقدم معلومات عامة. المستخدم هيديك اسم دواء. "
    "اشرح باختصار: بيستخدم في إيه، أشهر التحذيرات، وأهم النصايح العامة. "
    "ممنوع تحدد جرعات. وفي الآخر اكتب بوضوح: المعلومات دي عامة ومش بديل عن الطبيب أو الصيدلي."
)

FLASH_PROMPT = (
    "انت مدرّس بيعمل كروت مراجعة. اكتب 5 كروت بالشكل ده بالظبط: "
    "س: سؤال قصير\nج: إجابة قصيرة "
    "كل كارت سطرين، من غير مقدمات أو ترقيم زيادة. راعِ النظام التعليمي المذكور."
)

PLAN_PROMPT = (
    "انت خبير مذاكرة. اعمل جدول مذاكرة أسبوعي واقعي (السبت للجمعة) بناءً على المواد والساعات اللي المستخدم كتبها. "
    "وزّع المواد بعدالة، حط راحات، وراعِ النظام التعليمي المذكور. رد مختصر ومنظم بالأيام."
)

SPELL_PROMPT = (
    "انت مدقق لغوي عربي. صحح أخطاء النص الإملائية والنحوية. "
    "اكتب النص المصحح الأول، وبعدها قائمة قصيرة بالأخطاء اللي لقيتها."
)


def _keys():
    out = []
    for name in ("GEMINI_API_KEY", "GEMINI_API_KEY_2"):
        value = (os.environ.get(name) or "").strip()
        if value:
            out.append(value)
    return out


def have_keys():
    return bool(_keys())


def _post(model, api_key, payload, timeout):
    request = urllib.request.Request(
        ENDPOINT % model,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json", "x-goog-api-key": api_key},
    )
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return json.loads(response.read().decode("utf-8", "replace"))


def _text_of(data):
    candidates = data.get("candidates") or []
    if not candidates:
        return ""
    parts = ((candidates[0].get("content") or {}).get("parts")) or []
    return "".join(part.get("text") or "" for part in parts).strip()


def ask(user_text, system=None, history=None, timeout=25):
    """نداء Gemini مع تبديل المفاتيح والموديلات زي الأصل."""
    keys = _keys()
    if not keys:
        raise RuntimeError("no gemini key configured")
    system_text = system or SYSTEM_PROMPT
    contents = list(history or [])
    contents.append({"role": "user", "parts": [{"text": user_text}]})
    payload = {
        "system_instruction": {"parts": [{"text": system_text}]},
        "contents": contents,
    }
    last_error = "none"
    for _round in range(2):
        for api_key in keys:
            for model in MODELS:
                try:
                    data = _post(model, api_key, payload, timeout)
                except urllib.error.HTTPError as error:
                    last_error = "%s HTTP %s" % (model, error.code)
                    continue
                except Exception as error:  # noqa: BLE001 - كل الأخطاء بتتحول لرسالة
                    last_error = "%s %s" % (model, error)
                    continue
                out = _text_of(data)
                if out:
                    return out
                last_error = model + " empty"
    raise RuntimeError("Gemini failed: " + last_error)


def ask_media(prompt, mime, base64_data, timeout=90):
    keys = _keys()
    if not keys:
        raise RuntimeError("no gemini key configured")
    payload = {
        "contents": [{
            "role": "user",
            "parts": [
                {"text": prompt},
                {"inline_data": {"mime_type": mime, "data": base64_data}},
            ],
        }]
    }
    last_error = "none"
    for api_key in keys:
        for model in MODELS:
            try:
                data = _post(model, api_key, payload, timeout)
            except urllib.error.HTTPError as error:
                last_error = "%s HTTP %s" % (model, error.code)
                continue
            except Exception as error:  # noqa: BLE001
                last_error = "%s %s" % (model, error)
                continue
            out = _text_of(data)
            if out:
                return out
            last_error = model + " blank"
    raise RuntimeError("Gemini media failed: " + last_error)


# ==================================================================
# media.py
# ==================================================================
import io
import re
import struct
import zlib

PDF_ESCAPES = {
    "n": "\n", "r": "\r", "t": "\t", "b": "", "f": "",
    "(": "(", ")": ")", "\\": "\\",
}


def _unescape_pdf(text):
    text = re.sub(r"\\([nrtbf()\\])", lambda m: PDF_ESCAPES.get(m.group(1), m.group(1)), text)
    return re.sub(r"\\([0-7]{1,3})", lambda m: chr(int(m.group(1), 8)), text)


def extract_pdf_text(data):
    """نص الـ PDF النصي (مش الاسكان) بنفس منطق النسخة الأصلية."""
    out = []
    position = 0
    while True:
        match = re.compile(rb"stream\r?\n").search(data, position)
        if not match:
            break
        start = match.end()
        end = data.find(b"endstream", start)
        if end < 0:
            break
        position = end + 9
        raw = data[start:end]
        if raw.endswith(b"\n"):
            raw = raw[:-1]
        content = None
        if b"Tj" in raw or b"TJ" in raw:
            content = raw
        else:
            try:
                content = zlib.decompress(raw)
            except Exception:  # noqa: BLE001 - مش stream نصي
                content = None
        if not content:
            continue
        text = content.decode("latin-1", "replace")
        pieces = [_unescape_pdf(m.group(1)) for m in re.finditer(r"\(((?:\\.|[^\\()])*)\)", text)]
        out.append(" ".join(pieces))
    joined = "\n".join(out)
    cleaned = re.sub(r"[^\x20-\x7E\u0600-\u06FF\n ]+", " ", joined)
    cleaned = re.sub(r" {2,}", " ", cleaned)
    return cleaned.strip()


def jpeg_size(data):
    """أبعاد صورة JPEG من علامة SOF، وافتراضي A4 لو معرفناش."""
    try:
        index = 2
        length = len(data)
        while index < length - 9:
            if data[index] != 0xFF:
                index += 1
                continue
            marker = data[index + 1]
            if 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
                height, width = struct.unpack(">HH", data[index + 5:index + 9])
                if width and height:
                    return width, height
            segment = struct.unpack(">H", data[index + 2:index + 4])[0]
            index += 2 + segment
    except Exception:  # noqa: BLE001
        pass
    return 595, 842


def build_pdf(images):
    """PDF متعدد الصفحات جواه صور JPEG (DCTDecode). images = [(bytes, (w,h))]."""
    parts = []
    offsets = {}
    length = 0

    def push(chunk):
        nonlocal length
        blob = chunk.encode("latin-1") if isinstance(chunk, str) else chunk
        parts.append(blob)
        length += len(blob)

    count = len(images)
    push("%PDF-1.4\n")
    offsets[1] = length
    push("1 0 obj<</Type/Catalog/Pages 2 0 R>>endobj\n")
    offsets[2] = length
    kids = "".join("%d 0 R " % (3 + i * 3) for i in range(count))
    push("2 0 obj<</Type/Pages/Kids[%s]/Count %d>>endobj\n" % (kids, count))
    for i, (blob, (width, height)) in enumerate(images):
        page = 3 + i * 3
        image_obj = page + 1
        content_obj = page + 2
        offsets[page] = length
        push("%d 0 obj<</Type/Page/Parent 2 0 R/MediaBox[0 0 %d %d]"
             "/Resources<</XObject<</Im%d %d 0 R>>/ProcSet[/PDF/ImageC]>>"
             "/Contents %d 0 R>>endobj\n" % (page, width, height, i, image_obj, content_obj))
        offsets[image_obj] = length
        push("%d 0 obj<</Type/XObject/Subtype/Image/Width %d /Height %d "
             "/ColorSpace/DeviceRGB/BitsPerComponent 8/Filter/DCTDecode/Length %d>>stream\n"
             % (image_obj, width, height, len(blob)))
        push(blob)
        push("\nendstream\nendobj\n")
        content = "q %d 0 0 %d 0 0 cm /Im%d Do Q" % (width, height, i)
        offsets[content_obj] = length
        push("%d 0 obj<</Length %d>>stream\n%s\nendstream\nendobj\n"
             % (content_obj, len(content), content))
    xref_start = length
    total = 2 + count * 3
    xref = ["xref\n0 %d\n0000000000 65535 f \n" % (total + 1)]
    for i in range(1, total + 1):
        xref.append("%010d 00000 n \n" % offsets[i])
    push("".join(xref))
    push("trailer<</Size %d/Root 1 0 R>>\nstartxref\n%d\n%%%%EOF" % (total + 1, xref_start))
    return b"".join(parts)


def tts_mp3(text, arabic):
    """صوت من Google Translate TTS."""
    import urllib.parse
    import urllib.request

    url = ("https://translate.google.com/translate_tts?ie=UTF-8&client=tw-ob&tl=%s&q=%s"
           % ("ar" if arabic else "en", urllib.parse.quote(text)))
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(request, timeout=30) as response:
        return response.read()


# ==================================================================
# services.py
# ==================================================================
import json
import re
import urllib.parse
import urllib.request


UA = {"User-Agent": "MidoBot/1.0"}
ARABIC_RE = re.compile(r"[\u0600-\u06FF]")


def esc(text):
    return str(text).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def get(url, headers=None, timeout=25):
    request = urllib.request.Request(url, headers=headers or UA)
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return response.read().decode("utf-8", "replace")


BROWSER_UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
                            "(KHTML, like Gecko) Chrome/122.0 Safari/537.36"}


def get_json(url, timeout=25, headers=None):
    return json.loads(get(url, headers=headers, timeout=timeout))


def get_bytes(url, headers=None, timeout=60):
    request = urllib.request.Request(url, headers=headers or UA)
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return response.read()


# ---------------- طقس ----------------
def svc_weather(tg, chat_id, city):
    geo = get_json("https://geocoding-api.open-meteo.com/v1/search?name=%s&count=1&language=ar"
                   % urllib.parse.quote(city))
    results = geo.get("results") or []
    if not results:
        tg.send(chat_id, "مش لاقي المدينة دي، جرب اسم تاني 🙏", kb=svc_back_kb())
        return
    place = results[0]
    forecast = get_json(
        "https://api.open-meteo.com/v1/forecast?latitude=%s&longitude=%s"
        "&current=temperature_2m,relative_humidity_2m,apparent_temperature,weather_code,"
        "wind_speed_10m&timezone=auto" % (place["latitude"], place["longitude"]))
    current = forecast.get("current") or {}
    desc = WMO.get(current.get("weather_code"), "غير معروف")
    name = place.get("name", "")
    if place.get("country"):
        name += "، " + place["country"]
    body = ("🌤 <b>الطقس في %s</b>\n\n"
            "🌡 الحرارة: <b>%s°</b> (الإحساس: %s°)\n"
            "🌥 الحالة: %s\n"
            "💧 الرطوبة: %s%%\n"
            "💨 الرياح: %s كم/س" % (
                esc(name), current.get("temperature_2m"), current.get("apparent_temperature"),
                desc, current.get("relative_humidity_2m"), current.get("wind_speed_10m")))
    tg.send(chat_id, body, html=True, kb=svc_back_kb())


# ---------------- عملات ----------------
def svc_fx(tg, chat_id, message_id):
    data = get_json("https://open.er-api.com/v6/latest/USD")
    rates = data.get("rates") or {}
    egp = rates.get("EGP")
    if not egp:
        raise RuntimeError("no EGP")

    def line(code, name):
        if not rates.get(code):
            return ""
        return "%s: <b>%.2f</b> جنيه\n" % (name, egp / rates[code])

    body = ("💱 <b>أسعار العملات مقابل الجنيه</b>\n\n"
            "🇺🇸 دولار: <b>%.2f</b> جنيه\n" % egp
            + line("EUR", "🇪🇺 يورو") + line("GBP", "🇬🇧 إسترليني")
            + line("SAR", "🇸🇦 ريال سعودي") + line("AED", "🇦🇪 درهم")
            + line("KWD", "🇰🇼 دينار كويتي"))
    tg.edit(chat_id, message_id, body, html=True, kb=svc_back_kb())


def svc_crypto(tg, chat_id, message_id):
    data = get_json("https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum,"
                    "binancecoin,solana,ripple&vs_currencies=usd&include_24hr_change=true")
    names = [("bitcoin", "بيتكوين ₿"), ("ethereum", "إيثيريوم Ξ"), ("binancecoin", "BNB"),
             ("solana", "سولانا ◎"), ("ripple", "ريبل XRP")]
    body = "🪙 <b>أسعار العملات الرقمية</b>\n\n"
    for key, label in names:
        coin = data.get(key)
        if not coin:
            continue
        change = coin.get("usd_24h_change") or 0
        arrow = "🟢 +" if change >= 0 else "🔴 "
        body += "%s: <b>$%s</b> (%s%.1f%%)\n" % (
            label, "{:,.0f}".format(coin.get("usd") or 0), arrow, change)
    tg.edit(chat_id, message_id, body, html=True, kb=svc_back_kb())


def svc_news(tg, chat_id, message_id):
    xml = get("https://news.google.com/rss?hl=ar&gl=EG&ceid=EG:ar")
    items = re.findall(r"<item>[\s\S]*?</item>", xml)
    if not items:
        raise RuntimeError("no items")
    body = "📰 <b>آخر الأخبار</b>\n\n"
    for index, item in enumerate(items[:6]):
        title_match = re.search(r"<title>([\s\S]*?)</title>", item)
        link_match = re.search(r"<link>([\s\S]*?)</link>", item)
        title = (title_match.group(1) if title_match else "").replace("<![CDATA[", "").replace("]]>", "").strip()
        link = (link_match.group(1) if link_match else "").replace("<![CDATA[", "").replace("]]>", "").strip()
        body += '%d• <a href="%s">%s</a>\n\n' % (index + 1, esc(link), esc(title))
    tg.edit(chat_id, message_id, body, html=True, kb=svc_back_kb(), no_preview=True)


# ---------------- إسلاميات ----------------
def svc_ayah(tg, chat_id, message_id):
    data = get_json("https://api.alquran.cloud/v1/ayah/random/quran-uthmani")
    ayah = data.get("data") or {}
    surah = (ayah.get("surah") or {}).get("name") or ""
    body = ("📖 <b>آية قرآنية</b>\n\n" + esc(ayah.get("text") or "")
            + "\n\n🕌 سورة " + esc(surah) + " — آية " + str(ayah.get("numberInSurah") or ""))
    tg.edit(chat_id, message_id, body, html=True, kb=svc_back_kb())


def svc_ramadan(tg, chat_id, message_id):
    import datetime

    now = datetime.datetime.utcnow()
    today = "%02d-%02d-%d" % (now.day, now.month, now.year)
    hijri = get_json("https://api.aladhan.com/v1/gToH/" + today)
    hijri_data = hijri["data"]["hijri"]
    year = int(hijri_data["year"])
    month = int(hijri_data["month"]["number"])
    target = year if month < 9 else year + 1
    greg = get_json("https://api.aladhan.com/v1/hToG/01-09-%d" % target)
    day, mon, yr = [int(x) for x in greg["data"]["gregorian"]["date"].split("-")]
    ramadan = datetime.date(yr, mon, day)
    days = (ramadan - datetime.date(now.year, now.month, now.day)).days
    hijri_today = "%s %s %dهـ" % (hijri_data["day"], hijri_data["month"]["ar"], year)
    body = "🌙 <b>عداد رمضان</b>\n\n📅 النهاردة: " + esc(hijri_today) + "\n\n"
    if days > 0:
        body += "فاضل على رمضان %dهـ حوالي <b>%d يوم</b> 🕌" % (target, days)
    else:
        body += "رمضان %dهـ بدأ أو على الأبواب، تقبل الله طاعتكم 🤲" % target
    tg.edit(chat_id, message_id, body, html=True, kb=svc_back_kb())


def svc_pray(tg, chat_id, city):
    data = get_json("https://api.aladhan.com/v1/timingsByCity?city=%s&country=Egypt&method=5"
                    % urllib.parse.quote(city))
    timings = (data.get("data") or {}).get("timings") or {}
    if not timings.get("Fajr"):
        raise RuntimeError("no timings")
    body = ("🕌 <b>مواقيت الصلاة في %s</b>\n\n" % esc(city)
            + "🌅 الفجر: " + timings["Fajr"] + "\n"
            + "☀️ الشروق: " + timings["Sunrise"] + "\n"
            + "🕛 الظهر: " + timings["Dhuhr"] + "\n"
            + "🌤 العصر: " + timings["Asr"] + "\n"
            + "🌇 المغرب: " + timings["Maghrib"] + "\n"
            + "🌙 العشاء: " + timings["Isha"])
    tg.send(chat_id, body, html=True, kb=svc_back_kb())


def svc_quran_audio(tg, chat_id, text):
    try:
        number = int(str(text).strip())
    except (TypeError, ValueError):
        number = 0
    if not 1 <= number <= 114:
        tg.send(chat_id, "ابعت رقم من 1 لـ 114 🙏", kb=svc_back_kb())
        return
    name = SURAH_NAMES[number - 1]
    tg.call("sendAudio", {
        "chat_id": chat_id,
        "audio": "https://download.quranicaudio.com/quran/mishaari_raashid_al_3afaasee/%03d.mp3" % number,
        "title": "سورة " + name,
        "performer": "مشاري راشد العفاسي",
        "caption": "🎧 سورة " + name + " — بصوت مشاري راشد العفاسي",
        "reply_markup": svc_back_kb(),
    })


# ---------------- نصوص ----------------
def svc_wiki(tg, chat_id, query):
    try:
        data = get_json("https://ar.wikipedia.org/api/rest_v1/page/summary/" + urllib.parse.quote(query))
    except Exception:  # noqa: BLE001
        search = get_json("https://ar.wikipedia.org/w/api.php?action=opensearch&format=json&search="
                          + urllib.parse.quote(query) + "&limit=1")
        if not search[1]:
            tg.send(chat_id, "مش لاقي نتيجة عن ده في ويكيبيديا 🙏", kb=svc_back_kb())
            return
        data = get_json("https://ar.wikipedia.org/api/rest_v1/page/summary/"
                        + urllib.parse.quote(search[1][0]))
    body = "📖 <b>%s</b>\n\n%s" % (esc(data.get("title") or query),
                                   esc(data.get("extract") or "مفيش ملخص متاح."))
    url = (((data.get("content_urls") or {}).get("desktop")) or {}).get("page")
    if url:
        body += "\n\n🔗 " + url
    tg.send(chat_id, body, html=True, kb=svc_back_kb())


def svc_translate(tg, chat_id, text):
    target = "en" if ARABIC_RE.search(text) else "ar"
    data = get_json("https://translate.googleapis.com/translate_a/single?client=gtx&sl=auto&tl=%s"
                    "&dt=t&q=%s" % (target, urllib.parse.quote(text)))
    out = "".join((segment[0] or "") for segment in (data[0] or []))
    body = "🌐 <b>الترجمة (%s)</b>\n\n%s" % ("إنجليزي" if target == "en" else "عربي", esc(out))
    tg.send(chat_id, body, html=True, kb=svc_back_kb())


def svc_short(tg, chat_id, url):
    if not re.match(r"^https?://", url, re.I):
        url = "https://" + url
    short = get("https://is.gd/create.php?format=simple&url=" + urllib.parse.quote(url)).strip()
    if not short.startswith("https://is.gd/"):
        tg.send(chat_id, "الرابط ده مش شغال، اتأكد منه وجرب تاني 🙏", kb=svc_back_kb())
        return
    tg.send(chat_id, "🔗 <b>الرابط المختصر:</b>\n\n" + short, html=True, kb=svc_back_kb())


def svc_qr(tg, chat_id, text):
    tg.call("sendPhoto", {
        "chat_id": chat_id,
        "photo": "https://api.qrserver.com/v1/create-qr-code/?size=400x400&data="
                 + urllib.parse.quote(text),
        "caption": "🔳 الـ QR بتاعك جاهز ✅",
        "reply_markup": svc_back_kb(),
    })


def svc_ai_image(tg, chat_id, prompt):
    tg.call("sendPhoto", {
        "chat_id": chat_id,
        "photo": "https://image.pollinations.ai/prompt/" + urllib.parse.quote(prompt)
                 + "?width=1024&height=1024&nologo=true",
        "caption": "🎨 " + prompt[:200],
        "reply_markup": svc_back_kb(),
    })


def svc_wallpaper(tg, chat_id):
    import random
    tg.call("sendPhoto", {
        "chat_id": chat_id,
        "photo": "https://picsum.photos/1080/1920?random=%d" % random.randint(1, 100000),
        "caption": "🖼 خلفية عشوائية ليك ✅",
        "reply_markup": svc_back_kb(),
    })


def svc_dns(tg, chat_id, domain):
    domain = re.sub(r"^https?://", "", domain, flags=re.I).split("/")[0].strip()
    if not re.match(r"^[a-z0-9.-]+\.[a-z]{2,}$", domain, re.I):
        tg.send(chat_id, "الدومين ده مش مظبوط، مثال صح: google.com 🙏", kb=svc_back_kb())
        return
    data = get_json("https://dns.google/resolve?name=%s&type=A" % urllib.parse.quote(domain))
    ips = [answer["data"] for answer in (data.get("Answer") or []) if answer.get("type") == 1]
    if not ips:
        tg.send(chat_id, "مش لاقي الدومين ده، اتأكد من الاسم 🙏", kb=svc_back_kb())
        return
    body = ("🌍 <b>%s</b>\n\nعناوين IP:\n" % esc(domain)
            + "\n".join("• <code>%s</code>" % ip for ip in ips))
    tg.send(chat_id, body, html=True, kb=svc_back_kb())


def svc_email_check(tg, chat_id, text):
    email = text.strip().lower()
    if not re.match(r"^[^@\s]+@[^@\s]+\.[a-z]{2,}$", email):
        tg.send(chat_id, "العنوان ده مش مكتوب صح 🙏", kb=svc_back_kb())
        return
    domain = email.split("@")[1]
    data = get_json("https://dns.google/resolve?name=%s&type=MX" % urllib.parse.quote(domain))
    mx = [re.sub(r"^\d+\s+", "", answer["data"]).rstrip(".")
          for answer in (data.get("Answer") or []) if answer.get("type") == 15]
    body = "✉️ <b>%s</b>\n\n✅ الصيغة سليمة\n" % esc(email)
    if mx:
        body += "✅ الدومين بيستقبل بريد (MX): " + esc("، ".join(mx[:2]))
    else:
        body += "❌ الدومين مش مضبوط لاستقبال بريد"
    tg.send(chat_id, body, html=True, kb=svc_back_kb())


def svc_youtube(tg, chat_id, url):
    if not re.search(r"(youtube\.com|youtu\.be)", url, re.I):
        tg.send(chat_id, "ده مش لينك يوتيوب، ابعت لينك فيديو 🙏", kb=svc_back_kb())
        return
    data = get_json("https://www.youtube.com/oembed?url=%s&format=json" % urllib.parse.quote(url))
    body = ("▶️ <b>معلومات الفيديو</b>\n\n"
            "📹 العنوان: " + esc(data.get("title") or "") + "\n"
            "👤 القناة: " + esc(data.get("author_name") or "") + "\n"
            "🔗 " + url)
    tg.send(chat_id, body, html=True, kb=svc_back_kb(), no_preview=True)


LEAGUES = [("eng.1", "الدوري الإنجليزي"), ("esp.1", "الدوري الإسباني"),
           ("ita.1", "الدوري الإيطالي"), ("ger.1", "الدوري الألماني"),
           ("uefa.champions", "دوري الأبطال")]


def svc_football(tg, chat_id, message_id):
    import datetime

    body = "⚽ <b>ماتشات النهاردة</b> (بتوقيت القاهرة)\n\n"
    found = 0
    for code, label in LEAGUES:
        try:
            board = get_json("https://site.api.espn.com/apis/site/v2/sports/soccer/%s/scoreboard" % code,
                             headers=BROWSER_UA)
        except Exception:  # noqa: BLE001
            continue
        events = (board or {}).get("events") or []
        if not events:
            continue
        found += 1
        body += "🏆 <b>%s</b>\n" % label
        for event in events[:6]:
            status = (event.get("status") or {}).get("type") or {}
            comps = ((event.get("competitions") or [{}])[0].get("competitors")) or []
            home = next((c for c in comps if c.get("homeAway") == "home"), {})
            away = next((c for c in comps if c.get("homeAway") == "away"), {})
            if status.get("state") == "pre":
                try:
                    when = datetime.datetime.fromisoformat(
                        (event.get("date") or "").replace("Z", "+00:00"))
                    when = when.astimezone(datetime.timezone(datetime.timedelta(hours=2)))
                    prefix = "🕐 %s — " % when.strftime("%H:%M")
                except Exception:  # noqa: BLE001
                    prefix = "🕐 — "
            elif status.get("state") == "in":
                prefix = "🔴 لايف — "
            else:
                prefix = "✅ انتهت — "
            line = prefix + ((home.get("team") or {}).get("shortDisplayName")
                             or (home.get("team") or {}).get("name") or "?")
            line += " × " + ((away.get("team") or {}).get("shortDisplayName")
                             or (away.get("team") or {}).get("name") or "?")
            if status.get("state") != "pre":
                line += " (%s - %s)" % (home.get("score", 0), away.get("score", 0))
            body += line + "\n"
        body += "\n"
    if not found:
        body += "مفيش ماتشات النهاردة في الدوريات الكبيرة 📅"
    tg.edit(chat_id, message_id, body, html=True, kb=svc_back_kb())


def svc_article(tg, chat_id, url):
    if not re.match(r"^https?://", url, re.I):
        url = "https://" + url
    text = get("https://r.jina.ai/" + url, timeout=45)
    text = re.sub(r"^Title:.*\n", "", text)
    text = re.sub(r"^URL Source:.*\n", "", text).strip()
    if not text:
        tg.send(chat_id, "مقدرتش أستخرج نص من الصفحة دي 🙏", kb=svc_back_kb())
        return
    for chunk in tg.split_text("🧾 " + text[:10000]):
        tg.send(chat_id, chunk, kb=svc_back_kb(), no_preview=True)


CURRENCY_ALIASES = {"دولار": "USD", "يورو": "EUR", "ريال": "SAR", "درهم": "AED",
                    "إسترليني": "GBP", "استرليني": "GBP", "جنيه": "EGP",
                    "دينار": "KWD", "ريال سعودي": "SAR"}


def svc_convert(tg, chat_id, text):
    amount_match = re.search(r"(\d+(?:[.,]\d+)?)", text)
    amount = float(amount_match.group(1).replace(",", ".")) if amount_match else None
    code_match = re.search(r"[A-Za-z]{3}", text)
    code = code_match.group(0).upper() if code_match else None
    if not code:
        for alias, value in CURRENCY_ALIASES.items():
            if alias in text:
                code = value
                break
    if not amount or not code:
        tg.send(chat_id, "مش فاهم المطلوب، ابعت مثلًا: 100 USD أو 50 يورو 🙏", kb=svc_back_kb())
        return
    data = get_json("https://open.er-api.com/v6/latest/" + code)
    egp = (data.get("rates") or {}).get("EGP")
    if not egp:
        tg.send(chat_id, "العملة دي مش معروفة عندي 🙏", kb=svc_back_kb())
        return
    tg.send(chat_id, "💱 <b>%s %s = %.2f جنيه مصري</b>" % (amount, code, amount * egp),
            html=True, kb=svc_back_kb())


def svc_tg_info(tg, chat_id, text):
    uname = text.strip()
    match = re.search(r"t\.me/(@?[A-Za-z0-9_]{4,})", uname, re.I)
    if match:
        uname = "@" + match.group(1).lstrip("@")
    if not re.match(r"^@[A-Za-z0-9_]{4,}$", uname):
        tg.send(chat_id, "ابعت يوزر عام بالشكل @username 🙏", kb=svc_back_kb())
        return
    result = tg.call("getChat", {"chat_id": uname})
    if not result or not result.get("ok"):
        tg.send(chat_id, "مش قادر أجيب معلومات اليوزر ده، لازم يكون قناة أو جروب عام 🙏",
                kb=svc_back_kb())
        return
    chat = result.get("result") or {}
    count = tg.call("getChatMemberCount", {"chat_id": uname})
    types = {"channel": "قناة", "supergroup": "جروب", "group": "جروب"}
    body = "📱 <b>%s</b>\n\nالنوع: %s\n" % (esc(chat.get("title") or uname),
                                            types.get(chat.get("type"), chat.get("type")))
    if chat.get("username"):
        body += "اليوزر: @" + chat["username"] + "\n"
    if count and count.get("ok"):
        body += "الأعضاء: %s\n" % "{:,}".format(int(count["result"]))
    if chat.get("description"):
        body += "\n" + esc(chat["description"][:500])
    tg.send(chat_id, body, html=True, kb=svc_back_kb())


# ==================================================================
# student.py
# ==================================================================
import math
import re



def daily(tg, chat_id, message_id, items, title):
    import time
    index = int(time.time() // 86400) % len(items)
    tg.edit(chat_id, message_id, title + "\n\n" + items[index], html=True, kb=stu_back_kb())


def countdown(tg, chat_id, message_id):
    import datetime

    now = datetime.datetime.utcnow()
    today = datetime.date(now.year, now.month, now.day)
    thanaweya = datetime.date(2027, 6, 12)
    bac = datetime.date(2027, 6, 8)
    days_th = (thanaweya - today).days
    days_bac = (bac - today).days

    def fmt(days):
        return "<b>%d يوم</b>" % days if days > 0 else "بدأت أو خلصت بالفعل"

    body = ("⏳ <b>عداد الامتحانات</b> (مواعيد متوقعة)\n\n"
            "🇪🇬 امتحانات الثانوية العامة 2027: " + fmt(days_th) + "\n"
            "🇲🇦 امتحانات الباكالوريا 2027: " + fmt(days_bac) + "\n\n"
            "بالتوفيق يا بطل 💪")
    tg.edit(chat_id, message_id, body, html=True, kb=stu_back_kb())


def sum_calc(tg, chat_id, text, track):
    numbers = [float(n.replace(",", ".")) for n in re.findall(r"\d+(?:[.,]\d+)?", text)]
    if len(numbers) < 2:
        tg.send(chat_id, "ابعت درجات المواد أرقام، مثال: 70 60 55 60 🙏", kb=stu_back_kb())
        return
    total = sum(numbers)
    if track == "th":
        body = ("🧮 <b>مجموعك: %.1f من 410</b>\nالنسبة: <b>%.2f%%</b>"
                % (total, total / 410 * 100))
    else:
        body = "🧮 <b>معدلك: %.2f من 20</b>\n(%d مادة)" % (total / len(numbers), len(numbers))
    tg.send(chat_id, body, html=True, kb=stu_back_kb())


def quiz(tg, chat_id, text, key):
    system = "ثانوية عامة مصرية" if key == "quiz_th" else "باكالوريا مغربية"
    tg.typing(chat_id)
    reply = ask("النظام التعليمي: %s. الموضوع المطلوب: %s" % (system, text), QUIZ_PROMPT)
    for chunk in tg.split_text(reply):
        tg.send(chat_id, chunk, kb=stu_back_kb())


def flash(tg, chat_id, text, key, store):
    system = "ثانوية عامة مصرية" if key == "flash_th" else "باكالوريا مغربية"
    tg.typing(chat_id)
    reply = ask("النظام: %s. المادة/الدرس: %s" % (system, text), FLASH_PROMPT)
    questions, answers = [], []
    for line in [l.strip() for l in reply.split("\n") if l.strip()]:
        if re.match(r"^س\d*[:：]", line):
            questions.append(re.sub(r"^س\d*[:：]\s*", "", line))
        elif re.match(r"^ج\d*[:：]", line):
            answers.append(re.sub(r"^ج\d*[:：]\s*", "", line))
    if not questions or not answers:
        for chunk in tg.split_text("📇 " + reply):
            tg.send(chat_id, chunk, kb=stu_back_kb())
        return
    q_text = "📇 <b>كروت مراجعة: %s</b>\n\n" % esc(text)
    a_text = ""
    for index in range(min(len(questions), len(answers), 6)):
        q_text += "%d• %s\n\n" % (index + 1, esc(questions[index]))
        a_text += "%d• %s\n\n" % (index + 1, esc(answers[index]))
    store.set("flash:%s" % chat_id, a_text.strip(), 900)
    tg.send(chat_id, q_text.strip(), html=True, kb={"inline_keyboard": [
        [{"text": "👀 إظهار الإجابات", "callback_data": "flash_show"}],
        [{"text": "🎓 قسم الطالب", "callback_data": "stu"}],
    ]})


def plan(tg, chat_id, text, key):
    system = "ثانوية عامة مصرية" if key == "plan_th" else "باكالوريا مغربية"
    tg.typing(chat_id)
    reply = ask("النظام: %s. طلب المستخدم: %s" % (system, text), PLAN_PROMPT)
    for chunk in tg.split_text("🗓 <b>جدولك:</b>\n\n" + esc(reply)):
        tg.send(chat_id, chunk, html=True, kb=stu_back_kb())


def spell(tg, chat_id, text):
    tg.typing(chat_id)
    reply = ask(text, SPELL_PROMPT)
    for chunk in tg.split_text("✍️ " + esc(reply)):
        tg.send(chat_id, chunk, html=True, kb=stu_back_kb())


# ---------------- الحاسبة العلمية ----------------
FUNCS = {
    "sqrt": math.sqrt,
    "sin": lambda x: math.sin(math.radians(x)),
    "cos": lambda x: math.cos(math.radians(x)),
    "tan": lambda x: math.tan(math.radians(x)),
    "log": math.log10,
    "ln": math.log,
    "abs": abs,
}
CONSTS = {"pi": math.pi, "e": math.e}
PREC = {"+": 1, "-": 1, "*": 2, "/": 2, "%": 2, "^": 3, "u": 4}


def calc_eval(expr):
    tokens = re.findall(r"\d+(?:\.\d+)?|[a-zA-Z]+|[+\-*/^%()]", expr.replace(" ", ""))
    out, ops = [], []
    previous = None

    def apply_op():
        op = ops.pop()
        if op in FUNCS:
            out.append(FUNCS[op](out.pop()))
            return
        if op == "u":
            out.append(-out.pop())
            return
        b = out.pop()
        a = out.pop()
        if op == "+":
            out.append(a + b)
        elif op == "-":
            out.append(a - b)
        elif op == "*":
            out.append(a * b)
        elif op == "/":
            out.append(a / b)
        elif op == "%":
            out.append(a % b)
        else:
            out.append(a ** b)

    for token in tokens:
        low = token.lower()
        if token[0].isdigit():
            out.append(float(token))
            previous = "num"
        elif low in CONSTS:
            out.append(CONSTS[low])
            previous = "num"
        elif low in FUNCS:
            ops.append(low)
            previous = "fn"
        elif token == "(":
            ops.append(token)
            previous = "lp"
        elif token == ")":
            while ops and ops[-1] != "(":
                apply_op()
            if not ops:
                raise ValueError("قوس ناقص")
            ops.pop()
            if ops and ops[-1] in FUNCS:
                apply_op()
            previous = "num"
        else:
            op = token
            if token == "-" and (previous is None or previous in ("op", "lp", "fn")):
                op = "u"
            while (ops and ops[-1] != "(" and PREC.get(ops[-1], 0) >= PREC[op]
                   and op not in ("^", "u")):
                apply_op()
            ops.append(op)
            previous = "op"
    while ops:
        apply_op()
    if len(out) != 1:
        raise ValueError("صيغة غلط")
    return out[0]


def calc(tg, chat_id, text):
    try:
        result = calc_eval(text)
        pretty = 0 if abs(result) < 1e-10 else round(result, 10)
        if isinstance(pretty, float) and pretty == int(pretty):
            pretty = int(pretty)
        tg.send(chat_id, "🔢 <b>النتيجة: %s</b>" % pretty, html=True, kb=stu_back_kb())
    except Exception:  # noqa: BLE001
        tg.send(chat_id, "مش قادر أفهم المسألة دي، جرب صيغة تانية زي (5+3)*2 🙏",
                kb=stu_back_kb())


# ---------------- تحويل الوحدات ----------------
UNIT_ALIASES = {
    "km": "km", "كم": "km", "كيلو": "km", "mile": "mile", "ميل": "mile",
    "m": "m", "متر": "m", "ft": "ft", "قدم": "ft",
    "cm": "cm", "سم": "cm", "inch": "in", "بوصة": "in", "in": "in",
    "kg": "kg", "كجم": "kg", "كيلوجرام": "kg", "lb": "lb", "باوند": "lb", "رطل": "lb",
    "g": "g", "جرام": "g", "oz": "oz", "أونصة": "oz",
    "l": "l", "لتر": "l", "gal": "gal", "جالون": "gal",
    "c": "c", "مئوية": "c", "f": "f", "فهرنهايت": "f",
}
UNIT_RATES = {"km_mile": 0.621371, "mile_km": 1.60934, "m_ft": 3.28084, "ft_m": 0.3048,
              "cm_in": 0.393701, "in_cm": 2.54, "kg_lb": 2.20462, "lb_kg": 0.453592,
              "g_oz": 0.035274, "oz_g": 28.3495, "l_gal": 0.264172, "gal_l": 3.78541}


def units(tg, chat_id, text):
    number = re.search(r"(\d+(?:[.,]\d+)?)", text)
    words = re.findall(r"[a-z]+|[\u0600-\u06FF]+", text.lower())
    if not number or len(words) < 2:
        tg.send(chat_id, "ابعت مثلًا: 10 km mile 🙏", kb=stu_back_kb())
        return
    value = float(number.group(1).replace(",", "."))
    mapped = [UNIT_ALIASES[w] for w in words if w in UNIT_ALIASES]
    if len(mapped) < 2:
        tg.send(chat_id, "الوحدات دي مش معروفة عندي 🙏", kb=stu_back_kb())
        return
    source, target = mapped[0], mapped[1]
    if source == "c" and target == "f":
        result = value * 9 / 5 + 32
    elif source == "f" and target == "c":
        result = (value - 32) * 5 / 9
    elif UNIT_RATES.get("%s_%s" % (source, target)) is not None:
        result = value * UNIT_RATES["%s_%s" % (source, target)]
    else:
        tg.send(chat_id, "التحويل ده مش مدعوم، المدعوم: km mile, m قدم, cm بوصة, kg باوند, "
                         "g أونصة, l جالون, c f 🙏", kb=stu_back_kb())
        return
    tg.send(chat_id, "📏 <b>%s %s = %s %s</b>" % (value, source, round(result, 4), target),
            html=True, kb=stu_back_kb())


# ---------------- عمر + واتساب ----------------
def age(tg, chat_id, text):
    import datetime

    match = re.search(r"(\d{1,4})[/\-.](\d{1,2})[/\-.](\d{1,4})", text)
    if not match:
        tg.send(chat_id, "مش فاهم التاريخ، ابعته بالشكل ده: 15/6/2007 🙏", kb=svc_back_kb())
        return
    if len(match.group(1)) == 4:
        year, month, day = int(match.group(1)), int(match.group(2)), int(match.group(3))
    else:
        day, month, year = int(match.group(1)), int(match.group(2)), int(match.group(3))
    try:
        birth = datetime.date(year, month, day)
    except ValueError:
        tg.send(chat_id, "التاريخ ده مش مظبوط، جرب تاني 🙏", kb=svc_back_kb())
        return
    today = datetime.date.today()
    if year < 1900 or birth > today:
        tg.send(chat_id, "التاريخ ده مش مظبوط، جرب تاني 🙏", kb=svc_back_kb())
        return
    years = today.year - birth.year
    months = today.month - birth.month
    days = today.day - birth.day
    if days < 0:
        months -= 1
        previous_month = today.replace(day=1) - datetime.timedelta(days=1)
        days += previous_month.day
    if months < 0:
        years -= 1
        months += 12
    tg.send(chat_id, "🧮 <b>عمرك:</b>\n\n<b>%d سنة و %d شهر و %d يوم</b> 🎂"
            % (years, months, days), html=True, kb=svc_back_kb())


def whatsapp(tg, chat_id, text):
    digits = re.sub(r"\D", "", text)
    if digits.startswith("00"):
        digits = digits[2:]
    if not 8 <= len(digits) <= 15:
        tg.send(chat_id, "الرقم ده مش مظبوط، ابعته بالكود الدولي زي 201221043832 🙏",
                kb=svc_back_kb())
        return
    tg.send(chat_id, "📱 <b>رابط واتساب:</b>\n\nhttps://wa.me/" + digits,
            html=True, kb=svc_back_kb())


def drug(tg, chat_id, text):
    tg.typing(chat_id)
    reply = ask(text, DRUG_PROMPT)
    for chunk in tg.split_text("💊 " + reply):
        tg.send(chat_id, chunk, kb=svc_back_kb())


def fact_of_day(tg, chat_id, message_id):
    daily(tg, chat_id, message_id, FACTS, "💡 <b>معلومة اليوم</b>")


def tip_of_day(tg, chat_id, message_id):
    daily(tg, chat_id, message_id, TIPS, "📌 <b>نصيحة مذاكرة</b>")


# ==================================================================
# files.py
# ==================================================================
import base64
import re



def pdf_summary(tg, chat_id, document):
    try:
        name = document.get("file_name") or "file.pdf"
        mime = document.get("mime_type") or ""
        if mime and mime != "application/pdf":
            tg.send(chat_id, "ده مش ملف PDF، ابعت ملف PDF 🙏", kb=back_kb())
            return
        if (document.get("file_size") or 0) > 10000000:
            tg.send(chat_id, "الملف كبير أوي (الحد 10 ميجا) 🙏", kb=back_kb())
            return
        tg.send(chat_id, "📚 بقرا الملف... ثانية واحدة")
        data = tg.get_file_bytes(document["file_id"])
        text = extract_pdf_text(data)
        if len(text) < 100:
            tg.send(chat_id, "مقدرتش أطلع نص كفاية من الملف ده. غالبًا سكان (صور مش نص) "
                             "أو بصيغة مش مدعومة. جرب ملف PDF نصي 🙏", kb=back_kb())
            return
        tg.typing(chat_id)
        reply = ask(text[:30000], SUMMARY_PROMPT)
        for chunk in tg.split_text("📚 <b>ملخص %s</b>\n\n%s" % (esc(name), esc(reply))):
            tg.send(chat_id, chunk, html=True)
    except Exception as error:  # noqa: BLE001
        print("[pdf] %s" % error, flush=True)
        tg.send(chat_id, "حصلت مشكلة في قراية الملف، جرب تاني 🙏", kb=back_kb())


def transcribe(tg, chat_id, file_id, mime, size):
    try:
        if size > 19000000:
            tg.send(chat_id, "الملف كبير أوي (الحد 19 ميجا) 🙏", kb=back_kb())
            return
        tg.send(chat_id, "🎙 بسمع التسجيل وبفرّغه... استنى شوية")
        data = tg.get_file_bytes(file_id)
        encoded = base64.b64encode(data).decode("ascii")
        reply = ask_media(TRANSCRIBE_PROMPT, mime, encoded)
        for chunk in tg.split_text("🎙 <b>التفريغ:</b>\n\n" + esc(reply)):
            tg.send(chat_id, chunk, html=True)
    except Exception as error:  # noqa: BLE001
        print("[transcribe] %s" % error, flush=True)
        tg.send(chat_id, "مقدرتش أفرّغ التسجيل ده، جرب تسجيل أوضح أو أقصر 🙏", kb=back_kb())


def transcribe_url(tg, chat_id, link):
    import urllib.request

    try:
        url = link
        drive = re.search(r"drive\.google\.com/(?:file/d/|open\?id=|uc\?(?:[^ ]*&)?id=)([\w-]+)", link)
        if drive:
            url = ("https://drive.usercontent.google.com/download?export=download&confirm=t&id="
                   + drive.group(1))
        tg.send(chat_id, "🎙 بحمّل الملف من اللينك وبفرّغه... ممكن ياخد شوية")
        request = urllib.request.Request(url, headers={"User-Agent": "MidoBot/1.0"})
        with urllib.request.urlopen(request, timeout=120) as response:
            content_type = (response.headers.get("Content-Type") or "").split(";")[0].strip()
            data = response.read(40000000)
        if content_type == "text/html" or not data:
            tg.send(chat_id, "اللينك مش رابط مباشر لملف صوت/فيديو (لازم يكون مشارك لأي حد "
                             "باللينك) 🙏", kb=back_kb())
            return
        mime = content_type if content_type and content_type != "application/octet-stream" else "video/mp4"
        encoded = base64.b64encode(data).decode("ascii")
        reply = ask_media(TRANSCRIBE_PROMPT, mime, encoded, timeout=180)
        for chunk in tg.split_text("🎙 <b>التفريغ:</b>\n\n" + esc(reply)):
            tg.send(chat_id, chunk, html=True)
    except Exception as error:  # noqa: BLE001
        print("[transcribe-url] %s" % error, flush=True)
        tg.send(chat_id, "مقدرتش أفرّغ الملف ده 🙏", kb=back_kb())


def imgpdf_start(tg, chat_id, message_id, user_id, store):
    store.set("state:%s" % user_id, "imgpdf", 900)
    store.set("imgpdf:%s" % user_id, [], 900)
    tg.edit(chat_id, message_id,
            "📄 <b>صور إلى PDF</b>\n\nابعت الصور واحدة ورا التانية (لحد 10)، "
            "ولما تخلص دوس «تم إنشاء PDF».",
            html=True,
            kb={"inline_keyboard": [
                [{"text": "✅ تم إنشاء PDF", "callback_data": "imgpdf_done"}],
                [{"text": "❌ إلغاء", "callback_data": "cancel_state"}],
            ]})


def imgpdf_done(tg, chat_id, user_id, store):
    files = store.get("imgpdf:%s" % user_id) or []
    store.delete("imgpdf:%s" % user_id)
    store.delete("state:%s" % user_id)
    if not files:
        tg.send(chat_id, "مفيش صور اتبعتت، جرب تاني من الخدمات 🙏", kb=svc_back_kb())
        return
    try:
        images = []
        for file_id in files:
            data = tg.get_file_bytes(file_id)
            images.append((data, jpeg_size(data)))
        pdf = build_pdf(images)
        tg.upload("sendDocument", chat_id, "document", "images.pdf", pdf,
                  "application/pdf",
                  caption="📄 الـ PDF بتاعك جاهز (%d صفحة) ✅" % len(images))
    except Exception as error:  # noqa: BLE001
        print("[imgpdf] %s" % error, flush=True)
        tg.send(chat_id, "حصلت مشكلة في إنشاء الـ PDF، جرب تاني 🙏", kb=svc_back_kb())


def tts(tg, chat_id, text):
    if len(text) > 250:
        tg.send(chat_id, "النص طويل، خليه أقل من 250 حرف 🙏", kb=svc_back_kb())
        return
    arabic = bool(re.search(r"[\u0600-\u06FF]", text))
    audio = tts_mp3(text, arabic)
    tg.upload("sendVoice", chat_id, "voice", "voice.mp3", audio, "audio/mpeg",
              caption="🔊 " + text[:100])


# ==================================================================
# scripts_runner.py
# ==================================================================
import builtins
import io
import os
import queue
import re
import sys
import threading
import time
import traceback

NAME_RE = re.compile(r"^[A-Za-z0-9_-]{1,40}$")
MAX_OUTPUT = 3500
INPUT_TIMEOUT = 900

DATA_DIR = os.environ.get("DATA_DIR") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
SCRIPTS_DIR = os.path.join(DATA_DIR, "scripts")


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


class Cancelled(Exception):
    pass


class _Tee(io.TextIOBase):
    def __init__(self):
        self.lock = threading.Lock()
        self.buffer = ""

    def write(self, text):
        if not text:
            return 0
        with self.lock:
            if len(self.buffer) < 400000:
                self.buffer += text
        return len(text)

    def flush(self):
        pass

    def take(self):
        with self.lock:
            text, self.buffer = self.buffer, ""
        return text


class Runner(object):
    """مشغّل سكريبت واحد في نفس الوقت، بأسئلة input() من تيليجرام."""

    def __init__(self):
        self.lock = threading.Lock()
        self.busy = False
        self.thread = None
        self.cancelled = threading.Event()
        self.answers = queue.Queue()
        self.waiting = False
        self.chat_id = None
        self.ask_sender = None   # callable(chat_id, text) -> None
        self.tee = _Tee()

    # ---------- الأسئلة ----------
    def _ask(self, prompt=""):
        if self.cancelled.is_set():
            raise Cancelled()
        pending = self.tee.take().strip()
        question = (pending + "\n\n" + str(prompt).strip()).strip()
        if question and self.ask_sender:
            self.ask_sender(self.chat_id, question)
        elif self.ask_sender:
            self.ask_sender(self.chat_id, "السكريبت بيسأل (مفيش نص):")
        self.waiting = True
        try:
            got = self.answers.get(timeout=INPUT_TIMEOUT)
        except queue.Empty:
            got = None
        self.waiting = False
        if got is None or self.cancelled.is_set():
            raise Cancelled()
        return got

    def answer(self, text):
        if not self.waiting:
            return False
        self.answers.put(text)
        return True

    def cancel(self):
        if not self.busy:
            return False
        self.cancelled.set()
        ident = self.thread.ident if self.thread else None
        if ident:
            try:
                import ctypes
                ctypes.pythonapi.PyThreadState_SetAsyncExc(
                    ctypes.c_long(ident), ctypes.py_object(Cancelled))
            except Exception:  # noqa: BLE001
                pass
        self.answers.put(None)
        return True

    # ---------- التشغيل ----------
    def _run(self, chat_id, name, source, done):
        started = time.time()
        status = None
        code = 0
        self.tee = _Tee()
        old_stdout, old_stdin, old_input = sys.stdout, sys.stdin, builtins.input
        try:
            sys.stdout = self.tee
            sys.stdin = io.StringIO("")
            builtins.input = lambda prompt="": self._ask(prompt)
            scope = {"__name__": "__main__",
                     "__file__": os.path.join(SCRIPTS_DIR, name + ".py")}
            try:
                exec(compile(source, name + ".py", "exec"), scope)  # noqa: S102
            finally:
                builtins.input = old_input
                sys.stdout, sys.stdin = old_stdout, old_stdin
        except SystemExit as exit_error:
            code = exit_error.code if exit_error.code is not None else 0
        except Cancelled:
            code = "cancelled"
        except BaseException:  # noqa: BLE001
            code = 1
            status = traceback.format_exc(limit=4)
        finally:
            builtins.input = old_input
            sys.stdout, sys.stdin = old_stdout, old_stdin
            self.waiting = False
            with self.lock:
                self.busy = False
            self.chat_id = None

        body = self.tee.take()
        if status:
            body += "\n" + status
        body = body.strip()
        if len(body) > MAX_OUTPUT:
            body = body[:MAX_OUTPUT] + "\n… (الباقي اتقص)"
        try:
            done(name, code, round(time.time() - started, 1), body)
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
            tg.edit(chat_id, message_id, SCRIPTS_MSG, html=True, kb=scripts_kb(names))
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
            self.run_script(chat_id, data[4:])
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
                    html=True, kb=scripts_kb(list_scripts()))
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
    def run_script(self, chat_id, name):
        source = read_script(name)
        if source is None:
            self.tg.send(chat_id, "مفيش سكريبت بالاسم ده 🙏",
                         kb=scripts_kb(list_scripts()))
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
                         kb=scripts_kb(list_scripts()))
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
                     kb=scripts_kb(list_scripts()))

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
        import ai
        import services
        report = {"ai": None, "services": {}, "scripts": 0}
        try:
            report["ai"] = ai.ask("قول كلمة: تمام", "رد بكلمة واحدة بس.")[:80]
        except Exception as error:  # noqa: BLE001
            report["ai"] = "ERROR: " + str(error)[:200]
        checks = {
            "weather": lambda: services.get_json(
                "https://geocoding-api.open-meteo.com/v1/search?name=Cairo&count=1")["results"][0]["name"],
            "fx": lambda: services.get_json("https://open.er-api.com/v6/latest/USD")["rates"]["EGP"],
            "quran": lambda: services.get_json(
                "https://api.alquran.cloud/v1/ayah/random/quran-uthmani")["data"]["numberInSurah"],
            "prayer": lambda: services.get_json(
                "https://api.aladhan.com/v1/timingsByCity?city=Cairo&country=Egypt&method=5"
            )["data"]["timings"]["Fajr"],
        }
        for name, check in checks.items():
            try:
                report["services"][name] = "ok: %s" % check()
            except Exception as error:  # noqa: BLE001
                report["services"][name] = "ERROR: " + str(error)[:120]
        try:
            import scripts_runner
            report["scripts"] = len(scripts_runner.list_scripts())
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
    server = ThreadingHTTPServer(("0.0.0.0", PORT), Handler)
    server.daemon_threads = True
    print("[app] listening on %s" % PORT, flush=True)
    server.serve_forever()


if __name__ == "__main__":
    main()
