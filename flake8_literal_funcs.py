"""مولّد تلقائياً — مكتبة flake8_literal لـ APL.

مكتبة flake8_literal للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flake8_literal، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLAKE8_LITERAL_FUNCS = {
    "فلاك_8_ليتيرال_تشيكير_تشيكير": "flake8_literal.checker.Checker",
    "فلاك_8_ليتيرال_تشيكير_تشيكير_بارس_خيارات": "flake8_literal.checker.Checker.parse_options",
    "فلاك_8_ليتيرال_تشيكير_خيارات": "flake8_literal.checker.Options",
    "فلاك_8_ليتيرال_تشيكير_ليتيرال_تشيكير": "flake8_literal.checker.LiteralChecker",
    "فلاك_8_ليتيرال_تشيكير_ميساج": "flake8_literal.checker.Message",
    "فلاك_8_ليتيرال_تشيكير_ميساج_نص": "flake8_literal.checker.Message.text",
    "فلاك_8_ليتيرال_راو_تشيكير_إعداد": "flake8_literal.raw_checker.Config",
    "فلاك_8_ليتيرال_راو_تشيكير_خيارات": "flake8_literal.raw_checker.Options",
    "فلاك_8_ليتيرال_راو_تشيكير_راو_تشيكير": "flake8_literal.raw_checker.RawChecker",
    "فلاك_8_ليتيرال_راو_تشيكير_راو_تشيكير_أضف_خيارات": "flake8_literal.raw_checker.RawChecker.add_options",
    "فلاك_8_ليتيرال_راو_تشيكير_راو_تشيكير_بارس_خيارات": "flake8_literal.raw_checker.RawChecker.parse_options",
    "فلاك_8_ليتيرال_راو_تشيكير_ري_باتيرن_راو": "flake8_literal.raw_checker.RePatternRaw",
    "فلاك_8_ليتيرال_راو_تشيكير_ري_باتيرن_راو_فروم_نص": "flake8_literal.raw_checker.RePatternRaw.from_str",
    "فلاك_8_ليتيرال_راو_تشيكير_ميساج": "flake8_literal.raw_checker.Message",
    "فلاك_8_ليتيرال_راو_تشيكير_ميساج_نص": "flake8_literal.raw_checker.Message.text",
    "فلاك_8_ليتيرال_كوت_تشيكير_إعداد": "flake8_literal.quote_checker.Config",
    "فلاك_8_ليتيرال_كوت_تشيكير_خيارات": "flake8_literal.quote_checker.Options",
    "فلاك_8_ليتيرال_كوت_تشيكير_كوت_تشيكير": "flake8_literal.quote_checker.QuoteChecker",
    "فلاك_8_ليتيرال_كوت_تشيكير_كوت_تشيكير_أضف_خيارات": "flake8_literal.quote_checker.QuoteChecker.add_options",
    "فلاك_8_ليتيرال_كوت_تشيكير_كوت_تشيكير_بارس_خيارات": "flake8_literal.quote_checker.QuoteChecker.parse_options",
    "فلاك_8_ليتيرال_كوت_تشيكير_كوت_نوع": "flake8_literal.quote_checker.QuoteType",
    "فلاك_8_ليتيرال_كوت_تشيكير_كوت_نوع_فروم_نص": "flake8_literal.quote_checker.QuoteType.from_str",
    "فلاك_8_ليتيرال_كوت_تشيكير_ميساج": "flake8_literal.quote_checker.Message",
    "فلاك_8_ليتيرال_كوت_تشيكير_ميساج_نص": "flake8_literal.quote_checker.Message.text",
}

FLAKE8_LITERAL_CONSTS = {
    "فلاك_8_ليتيرال_تشيكير_TYPE_تشيكينج": "flake8_literal.checker.TYPE_CHECKING",
    "فلاك_8_ليتيرال_راو_تشيكير_TYPE_تشيكينج": "flake8_literal.raw_checker.TYPE_CHECKING",
    "فلاك_8_ليتيرال_كوت_تشيكير_TYPE_تشيكينج": "flake8_literal.quote_checker.TYPE_CHECKING",
}

IMPORT_MODULES = ['flake8_literal', 'flake8_literal.checker', 'flake8_literal.quote_checker', 'flake8_literal.raw_checker']
IMPORT_CHECK = r"(?<![\w.])(?:flake8_literal)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLAKE8_LITERAL_HELP = [
    "# flake8_literal - مكتبة flake8_literal للغة APL",
]

_FLAKE8_LITERAL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flake8_literal_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLAKE8_LITERAL_CONSTS:
        return FLAKE8_LITERAL_CONSTS[word]
    if word in FLAKE8_LITERAL_FUNCS:
        return FLAKE8_LITERAL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLAKE8_LITERAL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLAKE8_LITERAL_TOKEN.sub(_flake8_literal_replace, text)
