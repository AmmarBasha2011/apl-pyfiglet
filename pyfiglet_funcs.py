"""مولّد تلقائياً — مكتبة pyfiglet لـ APL.

الكتابة الفنية بالحروف.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyfiglet، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYFIGLET_FUNCS = {
    "فيجلت_بارس_كولور": "pyfiglet.parse_color",
    "فيجلت_برينت_فيجليت": "pyfiglet.print_figlet",
    "فيجلت_حرف_نوت_برينتيد": "pyfiglet.CharNotPrinted",
    "فيجلت_فونت_خطأ": "pyfiglet.FontError",
    "فيجلت_فونت_نوت_فاوند": "pyfiglet.FontNotFound",
    "فيجلت_فيجليت": "pyfiglet.Figlet",
    "فيجلت_فيجليت_بويلدير": "pyfiglet.FigletBuilder",
    "فيجلت_فيجليت_بويلدير_أضف_حرف_إلى_ضرب": "pyfiglet.FigletBuilder.addCharToProduct",
    "فيجلت_فيجليت_بويلدير_أضف_كور_حرف_رو_إلى_بوفير_رو": "pyfiglet.FigletBuilder.addCurCharRowToBufferRow",
    "فيجلت_فيجليت_بويلدير_بلانك_يكسيست": "pyfiglet.FigletBuilder.blankExist",
    "فيجلت_فيجليت_بويلدير_جلب_آخر_بلانك": "pyfiglet.FigletBuilder.getLastBlank",
    "فيجلت_فيجليت_بويلدير_جلب_حرف_عند": "pyfiglet.FigletBuilder.getCharAt",
    "فيجلت_فيجليت_بويلدير_جلب_حرف_ويدث_عند": "pyfiglet.FigletBuilder.getCharWidthAt",
    "فيجلت_فيجليت_بويلدير_جلب_كور_حرف": "pyfiglet.FigletBuilder.getCurChar",
    "فيجلت_فيجليت_بويلدير_جلب_كور_ويدث": "pyfiglet.FigletBuilder.getCurWidth",
    "فيجلت_فيجليت_بويلدير_جلب_يسار_سموشيد_حرف": "pyfiglet.FigletBuilder.getLeftSmushedChar",
    "فيجلت_فيجليت_بويلدير_جو_إلى_التالي_حرف": "pyfiglet.FigletBuilder.goToNextChar",
    "فيجلت_فيجليت_بويلدير_جوستيفي_نص": "pyfiglet.FigletBuilder.justifyString",
    "فيجلت_فيجليت_بويلدير_حدّث_سموشيد_حرف_ين_يسار_بوفير": "pyfiglet.FigletBuilder.updateSmushedCharInLeftBuffer",
    "فيجلت_فيجليت_بويلدير_ريبلاك_هاردبلانكس": "pyfiglet.FigletBuilder.replaceHardblanks",
    "فيجلت_فيجليت_بويلدير_ريتورن_ضرب": "pyfiglet.FigletBuilder.returnProduct",
    "فيجلت_فيجليت_بويلدير_سموش_اماونت": "pyfiglet.FigletBuilder.smushAmount",
    "فيجلت_فيجليت_بويلدير_سموش_تشارس": "pyfiglet.FigletBuilder.smushChars",
    "فيجلت_فيجليت_بويلدير_سموش_رو": "pyfiglet.FigletBuilder.smushRow",
    "فيجلت_فيجليت_بويلدير_فلوش_آخر_بوفير": "pyfiglet.FigletBuilder.flushLastBuffer",
    "فيجلت_فيجليت_بويلدير_فورمات_ضرب": "pyfiglet.FigletBuilder.formatProduct",
    "فيجلت_فيجليت_بويلدير_كوت_بوفير_عند_آخر_بلانك": "pyfiglet.FigletBuilder.cutBufferAtLastBlank",
    "فيجلت_فيجليت_بويلدير_كوت_بوفير_عند_آخر_حرف": "pyfiglet.FigletBuilder.cutBufferAtLastChar",
    "فيجلت_فيجليت_بويلدير_كوت_بوفير_كومون": "pyfiglet.FigletBuilder.cutBufferCommon",
    "فيجلت_فيجليت_بويلدير_كورينت_سموش_اماونت": "pyfiglet.FigletBuilder.currentSmushAmount",
    "فيجلت_فيجليت_بويلدير_هاندل_جديد_سطر": "pyfiglet.FigletBuilder.handleNewLine",
    "فيجلت_فيجليت_بويلدير_هل_نوت_فينيشيد": "pyfiglet.FigletBuilder.isNotFinished",
    "فيجلت_فيجليت_جلب_فونتس": "pyfiglet.Figlet.getFonts",
    "فيجلت_فيجليت_خطأ": "pyfiglet.FigletError",
    "فيجلت_فيجليت_ريندير_نص": "pyfiglet.Figlet.renderText",
    "فيجلت_فيجليت_رينديرينج_ينجين": "pyfiglet.FigletRenderingEngine",
    "فيجلت_فيجليت_رينديرينج_ينجين_ريندير": "pyfiglet.FigletRenderingEngine.render",
    "فيجلت_فيجليت_ضبط_فونت": "pyfiglet.Figlet.setFont",
    "فيجلت_فيجليت_ضرب": "pyfiglet.FigletProduct",
    "فيجلت_فيجليت_ضرب_ألحق": "pyfiglet.FigletProduct.append",
    "فيجلت_فيجليت_ضرب_جلب_نص": "pyfiglet.FigletProduct.getString",
    "فيجلت_فيجليت_فورمات": "pyfiglet.figlet_format",
    "فيجلت_فيجليت_فونت": "pyfiglet.FigletFont",
    "فيجلت_فيجليت_فونت_بريلود_فونت": "pyfiglet.FigletFont.preloadFont",
    "فيجلت_فيجليت_فونت_جلب_فونتس": "pyfiglet.FigletFont.getFonts",
    "فيجلت_فيجليت_فونت_حمّل_فونت": "pyfiglet.FigletFont.loadFont",
    "فيجلت_فيجليت_فونت_معلومات_فونت": "pyfiglet.FigletFont.infoFont",
    "فيجلت_فيجليت_فونت_هل_فاليد_فونت": "pyfiglet.FigletFont.isValidFont",
    "فيجلت_فيجليت_فونت_ينستال_فونتس": "pyfiglet.FigletFont.installFonts",
    "فيجلت_فيجليت_نص": "pyfiglet.FigletString",
    "فيجلت_فيجليت_نص_اعكس": "pyfiglet.FigletString.reverse",
    "فيجلت_فيجليت_نص_جديد_فروم_قائمة": "pyfiglet.FigletString.newFromList",
    "فيجلت_فيجليت_نص_ستريب_سوراوندينج_نيولينيس": "pyfiglet.FigletString.strip_surrounding_newlines",
    "فيجلت_فيجليت_نص_فليب": "pyfiglet.FigletString.flip",
    "فيجلت_فيجليت_نص_نورماليز_سوراوندينج_نيولينيس": "pyfiglet.FigletString.normalize_surrounding_newlines",
    "فيجلت_كولور_إلى_انسي": "pyfiglet.color_to_ansi",
    "فيجلت_مين": "pyfiglet.main",
    "فيجلت_ينفاليد_كولور": "pyfiglet.InvalidColor",
}

PYFIGLET_CONSTS = {
    "فيجلت_RESET_كولورس": "pyfiglet.RESET_COLORS",
    "فيجلت_افتراضي_FONT": "pyfiglet.DEFAULT_FONT",
    "فيجلت_شاريد_ديريكتوري": "pyfiglet.SHARED_DIRECTORY",
}

IMPORT_MODULES = ['pyfiglet']
IMPORT_CHECK = r"(?<![\w.])(?:pyfiglet)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYFIGLET_HELP = [
    "# pyfiglet - الكتابة الفنية بالحروف",
]

_PYFIGLET_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyfiglet_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYFIGLET_CONSTS:
        return PYFIGLET_CONSTS[word]
    if word in PYFIGLET_FUNCS:
        return PYFIGLET_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYFIGLET_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYFIGLET_TOKEN.sub(_pyfiglet_replace, text)
