"""مولّد تلقائياً — مكتبة decouple لـ APL.

إدارة إعدادات التطبيق.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية decouple، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DECOUPLE_FUNCS = {
    "ديكابل_إعداد": "decouple.Config",
    "ديكابل_إعداد_جلب": "decouple.Config.get",
    "ديكابل_اوتو_إعداد": "decouple.AutoConfig",
    "ديكابل_تشويسيس": "decouple.Choices",
    "ديكابل_ريبوسيتوري_سيكريت": "decouple.RepositorySecret",
    "ديكابل_ريبوسيتوري_يمبتي": "decouple.RepositoryEmpty",
    "ديكابل_ريبوسيتوري_ينف": "decouple.RepositoryEnv",
    "ديكابل_ريبوسيتوري_يني": "decouple.RepositoryIni",
    "ديكابل_سترتوبول": "decouple.strtobool",
    "ديكابل_كسف": "decouple.Csv",
    "ديكابل_ونديفينيد": "decouple.Undefined",
    "ديكابل_ونديفينيد_قيمة_خطأ": "decouple.UndefinedValueError",
}

DECOUPLE_CONSTS = {
    "ديكابل_افتراضي_ينكودينج": "decouple.DEFAULT_ENCODING",
    "ديكابل_ريبوسيتوري_يني_سيكتيون": "decouple.RepositoryIni.SECTION",
}

IMPORT_MODULES = ['decouple']
IMPORT_CHECK = r"(?<![\w.])(?:decouple)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DECOUPLE_HELP = [
    "# decouple - إدارة إعدادات التطبيق",
]

_DECOUPLE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _decouple_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DECOUPLE_CONSTS:
        return DECOUPLE_CONSTS[word]
    if word in DECOUPLE_FUNCS:
        return DECOUPLE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DECOUPLE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DECOUPLE_TOKEN.sub(_decouple_replace, text)
