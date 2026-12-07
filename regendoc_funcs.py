"""مولّد تلقائياً — مكتبة regendoc لـ APL.

مكتبة regendoc للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية regendoc، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

REGENDOC_FUNCS = {
    "ريجيندوك_اكتيونس_اكتب": "regendoc.actions.write",
    "ريجيندوك_اكتيونس_اكتيون": "regendoc.actions.Action",
    "ريجيندوك_اكتيونس_بروسيس": "regendoc.actions.process",
    "ريجيندوك_اكتيونس_ويب": "regendoc.actions.wipe",
    "ريجيندوك_بارس_بارس_اكتيونس": "regendoc.parse.parse_actions",
    "ريجيندوك_بارس_بلوكس": "regendoc.parse.blocks",
    "ريجيندوك_بارس_بلوكس_حسب_ماركدون": "regendoc.parse.blocks_by_markdown",
    "ريجيندوك_بارس_بلوكس_حسب_يندينت": "regendoc.parse.blocks_by_indent",
    "ريجيندوك_بارس_ديدينت": "regendoc.parse.dedent",
    "ريجيندوك_بارس_سطر_بلوك": "regendoc.parse.LineBlock",
    "ريجيندوك_بارس_كلاسيفي": "regendoc.parse.classify",
    "ريجيندوك_بارس_كوريكت_كونتينت": "regendoc.parse.correct_content",
    "ريجيندوك_برينت_ديف": "regendoc.print_diff",
    "ريجيندوك_تشيك_ملف": "regendoc.check_file",
    "ريجيندوك_سوبستيتوت_افتراضي_سوبستيتوتيرس": "regendoc.substitute.default_substituters",
    "ريجيندوك_سوبستيتوت_سوبستيتوت_ادريس": "regendoc.substitute.SubstituteAddress",
    "ريجيندوك_سوبستيتوت_سوبستيتوت_ادريس_ريبلاك_ادريس": "regendoc.substitute.SubstituteAddress.replace_address",
    "ريجيندوك_سوبستيتوت_سوبستيتوت_ريجيكس": "regendoc.substitute.SubstituteRegex",
    "ريجيندوك_سوبستيتوت_سوبستيتوت_ريجيكس_بارس": "regendoc.substitute.SubstituteRegex.parse",
    "ريجيندوك_شغّل": "regendoc.run",
    "ريجيندوك_مكتيمب": "regendoc.mktemp",
    "ريجيندوك_نورماليز_كونتينت": "regendoc.normalize_content",
    "ريجيندوك_وكس_سيتوب": "regendoc.ux_setup",
}

REGENDOC_CONSTS = {
}

IMPORT_MODULES = ['regendoc', 'regendoc.actions', 'regendoc.parse', 'regendoc.substitute']
IMPORT_CHECK = r"(?<![\w.])(?:regendoc)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

REGENDOC_HELP = [
    "# regendoc - مكتبة regendoc للغة APL",
]

_REGENDOC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _regendoc_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in REGENDOC_CONSTS:
        return REGENDOC_CONSTS[word]
    if word in REGENDOC_FUNCS:
        return REGENDOC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def REGENDOC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _REGENDOC_TOKEN.sub(_regendoc_replace, text)
