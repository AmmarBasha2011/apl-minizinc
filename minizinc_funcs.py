"""مولّد تلقائياً — مكتبة minizinc لـ APL.

مكتبة minizinc للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية minizinc، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MINIZINC_FUNCS = {
    "مينيزينك_أنواع_انون_ينوم": "minizinc.types.AnonEnum",
    "مينيزينك_أنواع_كونستر_ينوم": "minizinc.types.ConstrEnum",
    "مينيزينك_اناليس_مزن_اناليس": "minizinc.analyse.MznAnalyse",
    "مينيزينك_اناليس_مزن_اناليس_جد": "minizinc.analyse.MznAnalyse.find",
    "مينيزينك_اناليس_مزن_اناليس_شغّل": "minizinc.analyse.MznAnalyse.run",
    "مينيزينك_اناليس_ينلين_خيار": "minizinc.analyse.InlineOption",
    "مينيزينك_بيجمينتس_ميني_زينك_ليكسير": "minizinc.pygments.MiniZincLexer",
    "مينيزينك_جسون_ديكود_اسينك_جسون_تدفق": "minizinc.json.decode_async_json_stream",
    "مينيزينك_جسون_ديكود_جسون_تدفق": "minizinc.json.decode_json_stream",
    "مينيزينك_جسون_مزنجسون_ديكودير": "minizinc.json.MZNJSONDecoder",
    "مينيزينك_جسون_مزنجسون_ديكودير_ترانسفورم_ينوم_وبجيكت": "minizinc.json.MZNJSONDecoder.transform_enum_object",
    "مينيزينك_جسون_مزنجسون_ديكودير_مزن_وبجيكت_هوك": "minizinc.json.MZNJSONDecoder.mzn_object_hook",
    "مينيزينك_جسون_مزنجسون_ينكودير": "minizinc.json.MZNJSONEncoder",
    "مينيزينك_جسون_مزنجسون_ينكودير_افتراضي": "minizinc.json.MZNJSONEncoder.default",
    "مينيزينك_خطأ_اسيرتيون_خطأ": "minizinc.error.AssertionError",
    "مينيزينك_خطأ_بارس_خطأ": "minizinc.error.parse_error",
    "مينيزينك_خطأ_تضمين_خطأ": "minizinc.error.IncludeError",
    "مينيزينك_خطأ_خطأ_فروم_تدفق_وبج": "minizinc.error.error_from_stream_obj",
    "مينيزينك_خطأ_سيكليك_تضمين_خطأ": "minizinc.error.CyclicIncludeError",
    "مينيزينك_خطأ_سينتاكس_خطأ": "minizinc.error.SyntaxError",
    "مينيزينك_خطأ_كونفيجوراتيون_خطأ": "minizinc.error.ConfigurationError",
    "مينيزينك_خطأ_لوكاتيون": "minizinc.error.Location",
    "مينيزينك_خطأ_ميني_زينك_خطأ": "minizinc.error.MiniZincError",
    "مينيزينك_خطأ_ميني_زينك_وارنينج": "minizinc.error.MiniZincWarning",
    "مينيزينك_خطأ_نوع_خطأ": "minizinc.error.TypeError",
    "مينيزينك_خطأ_يفالواتيون_خطأ": "minizinc.error.EvaluationError",
    "مينيزينك_دريفير_دريفير": "minizinc.driver.Driver",
    "مينيزينك_دريفير_دريفير_افيلابل_سولفيرس": "minizinc.driver.Driver.available_solvers",
    "مينيزينك_دريفير_دريفير_جد": "minizinc.driver.Driver.find",
    "مينيزينك_دريفير_دريفير_ماك_افتراضي": "minizinc.driver.Driver.make_default",
    "مينيزينك_دزن_ارج_1_كونستروكت": "minizinc.dzn.arg1_construct",
    "مينيزينك_دزن_بارس_دزن": "minizinc.dzn.parse_dzn",
    "مينيزينك_دزن_تري_إلى_DZN": "minizinc.dzn.TreeToDZN",
    "مينيزينك_دزن_تري_إلى_DZN_اري": "minizinc.dzn.TreeToDZN.array",
    "مينيزينك_دزن_تري_إلى_DZN_اري_2_د": "minizinc.dzn.TreeToDZN.array2d",
    "مينيزينك_دزن_تري_إلى_DZN_خطأ": "minizinc.dzn.TreeToDZN.false",
    "مينيزينك_دزن_تري_إلى_DZN_صحيح": "minizinc.dzn.TreeToDZN.int",
    "مينيزينك_دزن_تري_إلى_DZN_صحيح_2": "minizinc.dzn.TreeToDZN.true",
    "مينيزينك_دزن_تري_إلى_DZN_ضبط": "minizinc.dzn.TreeToDZN.set",
    "مينيزينك_دزن_تري_إلى_DZN_عشري": "minizinc.dzn.TreeToDZN.float",
    "مينيزينك_دزن_تري_إلى_DZN_عنصر": "minizinc.dzn.TreeToDZN.item",
    "مينيزينك_دزن_تري_إلى_DZN_قيمة": "minizinc.dzn.TreeToDZN.value",
    "مينيزينك_دزن_تري_إلى_DZN_نص": "minizinc.dzn.TreeToDZN.string",
    "مينيزينك_دزن_تري_إلى_DZN_ونكنون": "minizinc.dzn.TreeToDZN.unknown",
    "مينيزينك_دزن_تري_إلى_DZN_يدينت": "minizinc.dzn.TreeToDZN.ident",
    "مينيزينك_سولفير_سولفير": "minizinc.solver.Solver",
    "مينيزينك_سولفير_سولفير_اوتبوت_كونفيجوراتيون": "minizinc.solver.Solver.output_configuration",
    "مينيزينك_سولفير_سولفير_حمّل": "minizinc.solver.Solver.load",
    "مينيزينك_سولفير_سولفير_كونفيجوراتيون": "minizinc.solver.Solver.configuration",
    "مينيزينك_سولفير_سولفير_لوكوب": "minizinc.solver.Solver.lookup",
    "مينيزينك_موديل_موديل": "minizinc.model.Model",
    "مينيزينك_موديل_موديل_أضف_ملف": "minizinc.model.Model.add_file",
    "مينيزينك_موديل_موديل_أضف_نص": "minizinc.model.Model.add_string",
    "مينيزينك_موديل_ميثود": "minizinc.model.Method",
    "مينيزينك_موديل_ميثود_فروم_نص": "minizinc.model.Method.from_string",
    "مينيزينك_موديل_ونكنون_يكسبريسيون": "minizinc.model.UnknownExpression",
    "مينيزينك_نتيجة_ستاتوس": "minizinc.result.Status",
    "مينيزينك_نتيجة_ستاتوس_فروم_اوتبوت": "minizinc.result.Status.from_output",
    "مينيزينك_نتيجة_ستاتوس_فروم_نص": "minizinc.result.Status.from_str",
    "مينيزينك_نتيجة_ستاتوس_يملك_سولوتيون": "minizinc.result.Status.has_solution",
    "مينيزينك_نتيجة_ضبط_حالة": "minizinc.result.set_stat",
    "مينيزينك_نتيجة_نتيجة": "minizinc.result.Result",
    "مينيزينك_هيلبيرس_بيانات_كلاس": "minizinc.helpers.DataClass",
    "مينيزينك_هيلبيرس_تشيك_سولوتيون": "minizinc.helpers.check_solution",
    "مينيزينك_هيلبيرس_تشيك_نتيجة": "minizinc.helpers.check_result",
    "مينيزينك_هيلبيرس_مهلة_خطأ": "minizinc.helpers.TimeoutError",
    "مينيزينك_ينستانك_ينستانك": "minizinc.instance.Instance",
    "مينيزينك_ينستانك_ينستانك_أضف_ملف": "minizinc.instance.Instance.add_file",
    "مينيزينك_ينستانك_ينستانك_أضف_نص": "minizinc.instance.Instance.add_string",
    "مينيزينك_ينستانك_ينستانك_اناليس": "minizinc.instance.Instance.analyse",
    "مينيزينك_ينستانك_ينستانك_برانتش": "minizinc.instance.Instance.branch",
    "مينيزينك_ينستانك_ينستانك_ديفيرس_سولوتيونس": "minizinc.instance.Instance.diverse_solutions",
    "مينيزينك_ينستانك_ينستانك_سولف": "minizinc.instance.Instance.solve",
    "مينيزينك_ينستانك_ينستانك_سولف_اسينك": "minizinc.instance.Instance.solve_async",
    "مينيزينك_ينستانك_ينستانك_سولوتيونس": "minizinc.instance.Instance.solutions",
    "مينيزينك_ينستانك_ينستانك_فلات": "minizinc.instance.Instance.flat",
    "مينيزينك_ينستانك_ينستانك_فيليس": "minizinc.instance.Instance.files",
}

MINIZINC_CONSTS = {
    "مينيزينك_دريفير_PIPE": "minizinc.driver.PIPE",
    "مينيزينك_ينستانك_سيباراتور": "minizinc.instance.SEPARATOR",
}

IMPORT_MODULES = ['minizinc', 'minizinc.analyse', 'minizinc.driver', 'minizinc.dzn', 'minizinc.error', 'minizinc.helpers', 'minizinc.instance', 'minizinc.json', 'minizinc.model', 'minizinc.pygments', 'minizinc.result', 'minizinc.solver', 'minizinc.types']
IMPORT_CHECK = r"(?<![\w.])(?:minizinc)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MINIZINC_HELP = [
    "# minizinc - مكتبة minizinc للغة APL",
]

_MINIZINC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _minizinc_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MINIZINC_CONSTS:
        return MINIZINC_CONSTS[word]
    if word in MINIZINC_FUNCS:
        return MINIZINC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MINIZINC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MINIZINC_TOKEN.sub(_minizinc_replace, text)
