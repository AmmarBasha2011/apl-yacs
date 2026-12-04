"""مولّد تلقائياً — مكتبة yacs لـ APL.

مكتبة yacs للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية yacs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

YACS_FUNCS = {
    "ياكس_إعداد_كفج_نود": "yacs.config.CfgNode",
    "ياكس_إعداد_كفج_نود_حمّل_كفج": "yacs.config.CfgNode.load_cfg",
    "ياكس_إعداد_كفج_نود_ديفروست": "yacs.config.CfgNode.defrost",
    "ياكس_إعداد_كفج_نود_ريجيستير_ديبريكاتيد_مفتاح": "yacs.config.CfgNode.register_deprecated_key",
    "ياكس_إعداد_كفج_نود_ريجيستير_ريناميد_مفتاح": "yacs.config.CfgNode.register_renamed_key",
    "ياكس_إعداد_كفج_نود_ريس_مفتاح_رينام_خطأ": "yacs.config.CfgNode.raise_key_rename_error",
    "ياكس_إعداد_كفج_نود_ضبط_جديد_الويد": "yacs.config.CfgNode.set_new_allowed",
    "ياكس_إعداد_كفج_نود_فريز": "yacs.config.CfgNode.freeze",
    "ياكس_إعداد_كفج_نود_فرّغ": "yacs.config.CfgNode.dump",
    "ياكس_إعداد_كفج_نود_كلون": "yacs.config.CfgNode.clone",
    "ياكس_إعداد_كفج_نود_مفتاح_هل_ديبريكاتيد": "yacs.config.CfgNode.key_is_deprecated",
    "ياكس_إعداد_كفج_نود_مفتاح_هل_ريناميد": "yacs.config.CfgNode.key_is_renamed",
    "ياكس_إعداد_كفج_نود_ميرج_فروم_قائمة": "yacs.config.CfgNode.merge_from_list",
    "ياكس_إعداد_كفج_نود_ميرج_فروم_ملف": "yacs.config.CfgNode.merge_from_file",
    "ياكس_إعداد_كفج_نود_ميرج_فروم_وثير_كفج": "yacs.config.CfgNode.merge_from_other_cfg",
    "ياكس_إعداد_كفج_نود_هل_جديد_الويد": "yacs.config.CfgNode.is_new_allowed",
    "ياكس_إعداد_كفج_نود_هل_فروزين": "yacs.config.CfgNode.is_frozen",
}

YACS_CONSTS = {
    "ياكس_إعداد_كفج_نود_NEW_الويد": "yacs.config.CfgNode.NEW_ALLOWED",
    "ياكس_إعداد_كفج_نود_ديبريكاتيد_KEYS": "yacs.config.CfgNode.DEPRECATED_KEYS",
    "ياكس_إعداد_كفج_نود_ريناميد_KEYS": "yacs.config.CfgNode.RENAMED_KEYS",
    "ياكس_إعداد_كفج_نود_يموتابل": "yacs.config.CfgNode.IMMUTABLE",
}

IMPORT_MODULES = ['yacs', 'yacs.config']
IMPORT_CHECK = r"(?<![\w.])(?:yacs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

YACS_HELP = [
    "# yacs - مكتبة yacs للغة APL",
]

_YACS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _yacs_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in YACS_CONSTS:
        return YACS_CONSTS[word]
    if word in YACS_FUNCS:
        return YACS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def YACS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _YACS_TOKEN.sub(_yacs_replace, text)
