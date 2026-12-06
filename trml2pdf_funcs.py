"""مولّد تلقائياً — مكتبة trml2pdf لـ APL.

مكتبة trml2pdf للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية trml2pdf، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TRML2PDF_FUNCS = {
    "ترمل_2_بدف_بارس_نص": "trml2pdf.parseString",
    "ترمل_2_بدف_دوك_دوسينيت": "trml2pdf.doc.docinit",
    "ترمل_2_بدف_دوك_رمل_تيمبلات": "trml2pdf.doc.RmlTemplate",
    "ترمل_2_بدف_دوك_رمل_تيمبلات_ريندير": "trml2pdf.doc.RmlTemplate.render",
    "ترمل_2_بدف_دوك_رمل_دوك": "trml2pdf.doc.RmlDoc",
    "ترمل_2_بدف_دوك_رمل_دوك_ريندير": "trml2pdf.doc.RmlDoc.render",
    "ترمل_2_بدف_ستيليس_رمل_ستيليس": "trml2pdf.styles.RmlStyles",
    "ترمل_2_بدف_ستيليس_رمل_ستيليس_بارا_ستيل_جلب": "trml2pdf.styles.RmlStyles.para_style_get",
    "ترمل_2_بدف_فلوابل_رمل_فلوابل": "trml2pdf.flowable.RmlFlowable",
    "ترمل_2_بدف_فلوابل_رمل_فلوابل_ريندير": "trml2pdf.flowable.RmlFlowable.render",
    "ترمل_2_بدف_كانف_رمل_دراو": "trml2pdf.canv.RmlDraw",
    "ترمل_2_بدف_كانف_رمل_دراو_ريندير": "trml2pdf.canv.RmlDraw.render",
    "ترمل_2_بدف_كانف_رمل_كانفاس": "trml2pdf.canv.RmlCanvas",
    "ترمل_2_بدف_كانف_رمل_كانفاس_ريندير": "trml2pdf.canv.RmlCanvas.render",
    "ترمل_2_بدف_كولور_جلب": "trml2pdf.color.get",
    "ترمل_2_بدف_وتيلس_اتر_جلب": "trml2pdf.utils.attr_get",
    "ترمل_2_بدف_وتيلس_صف_صحيح_جلب": "trml2pdf.utils.tuple_int_get",
    "ترمل_2_بدف_وتيلس_منطقي_جلب": "trml2pdf.utils.bool_get",
    "ترمل_2_بدف_وتيلس_نص_جلب": "trml2pdf.utils.text_get",
    "ترمل_2_بدف_وتيلس_ونيت_جلب": "trml2pdf.utils.unit_get",
}

TRML2PDF_CONSTS = {
}

IMPORT_MODULES = ['trml2pdf', 'trml2pdf.canv', 'trml2pdf.color', 'trml2pdf.doc', 'trml2pdf.flowable', 'trml2pdf.styles', 'trml2pdf.utils']
IMPORT_CHECK = r"(?<![\w.])(?:trml2pdf)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TRML2PDF_HELP = [
    "# trml2pdf - مكتبة trml2pdf للغة APL",
]

_TRML2PDF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _trml2pdf_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TRML2PDF_CONSTS:
        return TRML2PDF_CONSTS[word]
    if word in TRML2PDF_FUNCS:
        return TRML2PDF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TRML2PDF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TRML2PDF_TOKEN.sub(_trml2pdf_replace, text)
