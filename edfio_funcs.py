"""مولّد تلقائياً — مكتبة edfio لـ APL.

مكتبة edfio للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية edfio، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EDFIO_FUNCS = {
    "يدفيو_يدف_اقرأ_بدف": "edfio.edf.read_bdf",
    "يدفيو_يدف_اقرأ_يدف": "edfio.edf.read_edf",
    "يدفيو_يدف_انوتاتيونس_يدف_انوتاتيون": "edfio.edf_annotations.EdfAnnotation",
    "يدفيو_يدف_بدف": "edfio.edf.Bdf",
    "يدفيو_يدف_سيجنال_بدف_سيجنال": "edfio.edf_signal.BdfSignal",
    "يدفيو_يدف_سيجنال_يدف_سيجنال": "edfio.edf_signal.EdfSignal",
    "يدفيو_يدف_هيدير_انونيميزيد_تاريخ_خطأ": "edfio.edf_header.AnonymizedDateError",
    "يدفيو_يدف_هيدير_باتينت": "edfio.edf_header.Patient",
    "يدفيو_يدف_هيدير_باتينت_جلب_سوبفيلد": "edfio.edf_header.Patient.get_subfield",
    "يدفيو_يدف_هيدير_ريكوردينج": "edfio.edf_header.Recording",
    "يدفيو_يدف_هيدير_ريكوردينج_جلب_سوبفيلد": "edfio.edf_header.Recording.get_subfield",
    "يدفيو_يدف_يدف": "edfio.edf.Edf",
}

EDFIO_CONSTS = {
}

IMPORT_MODULES = ['edfio', 'edfio.edf', 'edfio.edf_annotations', 'edfio.edf_header', 'edfio.edf_signal']
IMPORT_CHECK = r"(?<![\w.])(?:edfio)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EDFIO_HELP = [
    "# edfio - مكتبة edfio للغة APL",
]

_EDFIO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _edfio_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EDFIO_CONSTS:
        return EDFIO_CONSTS[word]
    if word in EDFIO_FUNCS:
        return EDFIO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EDFIO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EDFIO_TOKEN.sub(_edfio_replace, text)
