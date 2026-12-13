# -*- coding: utf-8 -*-

"""نصوص وأدوات وخدمات ميدو: الكيبوردات، الذكاء الاصطناعي، الميديا، الخدمات، قسم الطالب، الملفات."""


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


PRIMARY_STYLES = {"ai", "stu", "svc", "quiz"}
SUCCESS_STYLES = {"pdf_summary", "transcribe", "new", "contact"}


def _btn(text, data=None, url=None, style=None):
    button = {"text": text}
    if data is not None:
        button["callback_data"] = data
    if url is not None:
        button["url"] = url
    if style:
        button["style"] = style
    return button


def style_rows(rows):
    """نفس ألوان أزرار ميدو الأصلية: أزرق للأقسام الأساسية، أخضر للجديد والتواصل."""
    for row in rows:
        for button in row:
            data = button.get("callback_data")
            if data in PRIMARY_STYLES:
                button["style"] = "primary"
            elif data in SUCCESS_STYLES:
                button["style"] = "success"
    return rows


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
    return {"inline_keyboard": style_rows(rows)}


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
    return {"inline_keyboard": style_rows(out)}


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


def scripts_kb(names, admin=False):
    rows = []
    current = []
    for name in names:
        current.append(_btn(name, "scr:" + name))
        if len(current) == 2:
            rows.append(current)
            current = []
    if current:
        rows.append(current)
    if admin:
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
