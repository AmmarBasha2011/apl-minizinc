Last updated: 2026-12-11

# مكتبة minizinc للغة APL

مكتبة minizinc للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `minizinc`.

## التثبيت

```
عمار مكتبة تحميل minizinc
```

أو من داخل مشروعك:

```apl
استورد minizinc
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `minizinc`، فلازم تكون متسطبة:

```
pip install minizinc
```

## الكلمات اللي بتضيفها

**79 عنصراً عربياً** (الدوال: 77، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مينيزينك_أنواع_انون_ينوم` | `minizinc.types.AnonEnum` | دالة |
| `مينيزينك_أنواع_كونستر_ينوم` | `minizinc.types.ConstrEnum` | دالة |
| `مينيزينك_اناليس_مزن_اناليس` | `minizinc.analyse.MznAnalyse` | دالة |
| `مينيزينك_اناليس_مزن_اناليس_جد` | `minizinc.analyse.MznAnalyse.find` | دالة |
| `مينيزينك_اناليس_مزن_اناليس_شغّل` | `minizinc.analyse.MznAnalyse.run` | دالة |
| `مينيزينك_اناليس_ينلين_خيار` | `minizinc.analyse.InlineOption` | دالة |
| `مينيزينك_بيجمينتس_ميني_زينك_ليكسير` | `minizinc.pygments.MiniZincLexer` | دالة |
| `مينيزينك_جسون_ديكود_اسينك_جسون_تدفق` | `minizinc.json.decode_async_json_stream` | دالة |
| `مينيزينك_جسون_ديكود_جسون_تدفق` | `minizinc.json.decode_json_stream` | دالة |
| `مينيزينك_جسون_مزنجسون_ديكودير` | `minizinc.json.MZNJSONDecoder` | دالة |
| `مينيزينك_جسون_مزنجسون_ديكودير_ترانسفورم_ينوم_وبجيكت` | `minizinc.json.MZNJSONDecoder.transform_enum_object` | دالة |
| `مينيزينك_جسون_مزنجسون_ديكودير_مزن_وبجيكت_هوك` | `minizinc.json.MZNJSONDecoder.mzn_object_hook` | دالة |
| `مينيزينك_جسون_مزنجسون_ينكودير` | `minizinc.json.MZNJSONEncoder` | دالة |
| `مينيزينك_جسون_مزنجسون_ينكودير_افتراضي` | `minizinc.json.MZNJSONEncoder.default` | دالة |
| `مينيزينك_خطأ_اسيرتيون_خطأ` | `minizinc.error.AssertionError` | دالة |
| `مينيزينك_خطأ_بارس_خطأ` | `minizinc.error.parse_error` | دالة |
| `مينيزينك_خطأ_تضمين_خطأ` | `minizinc.error.IncludeError` | دالة |
| `مينيزينك_خطأ_خطأ_فروم_تدفق_وبج` | `minizinc.error.error_from_stream_obj` | دالة |
| `مينيزينك_خطأ_سيكليك_تضمين_خطأ` | `minizinc.error.CyclicIncludeError` | دالة |
| `مينيزينك_خطأ_سينتاكس_خطأ` | `minizinc.error.SyntaxError` | دالة |
| `مينيزينك_خطأ_كونفيجوراتيون_خطأ` | `minizinc.error.ConfigurationError` | دالة |
| `مينيزينك_خطأ_لوكاتيون` | `minizinc.error.Location` | دالة |
| `مينيزينك_خطأ_ميني_زينك_خطأ` | `minizinc.error.MiniZincError` | دالة |
| `مينيزينك_خطأ_ميني_زينك_وارنينج` | `minizinc.error.MiniZincWarning` | دالة |
| `مينيزينك_خطأ_نوع_خطأ` | `minizinc.error.TypeError` | دالة |
| `مينيزينك_خطأ_يفالواتيون_خطأ` | `minizinc.error.EvaluationError` | دالة |
| `مينيزينك_دريفير_دريفير` | `minizinc.driver.Driver` | دالة |
| `مينيزينك_دريفير_دريفير_افيلابل_سولفيرس` | `minizinc.driver.Driver.available_solvers` | دالة |
| `مينيزينك_دريفير_دريفير_جد` | `minizinc.driver.Driver.find` | دالة |
| `مينيزينك_دريفير_دريفير_ماك_افتراضي` | `minizinc.driver.Driver.make_default` | دالة |
| `مينيزينك_دزن_ارج_1_كونستروكت` | `minizinc.dzn.arg1_construct` | دالة |
| `مينيزينك_دزن_بارس_دزن` | `minizinc.dzn.parse_dzn` | دالة |
| `مينيزينك_دزن_تري_إلى_DZN` | `minizinc.dzn.TreeToDZN` | دالة |
| `مينيزينك_دزن_تري_إلى_DZN_اري` | `minizinc.dzn.TreeToDZN.array` | دالة |
| `مينيزينك_دزن_تري_إلى_DZN_اري_2_د` | `minizinc.dzn.TreeToDZN.array2d` | دالة |
| `مينيزينك_دزن_تري_إلى_DZN_خطأ` | `minizinc.dzn.TreeToDZN.false` | دالة |
| `مينيزينك_دزن_تري_إلى_DZN_صحيح` | `minizinc.dzn.TreeToDZN.int` | دالة |
| `مينيزينك_دزن_تري_إلى_DZN_صحيح_2` | `minizinc.dzn.TreeToDZN.true` | دالة |
| `مينيزينك_دزن_تري_إلى_DZN_ضبط` | `minizinc.dzn.TreeToDZN.set` | دالة |
| `مينيزينك_دزن_تري_إلى_DZN_عشري` | `minizinc.dzn.TreeToDZN.float` | دالة |
| `مينيزينك_دزن_تري_إلى_DZN_عنصر` | `minizinc.dzn.TreeToDZN.item` | دالة |
| `مينيزينك_دزن_تري_إلى_DZN_قيمة` | `minizinc.dzn.TreeToDZN.value` | دالة |
| `مينيزينك_دزن_تري_إلى_DZN_نص` | `minizinc.dzn.TreeToDZN.string` | دالة |
| `مينيزينك_دزن_تري_إلى_DZN_ونكنون` | `minizinc.dzn.TreeToDZN.unknown` | دالة |
| `مينيزينك_دزن_تري_إلى_DZN_يدينت` | `minizinc.dzn.TreeToDZN.ident` | دالة |
| `مينيزينك_سولفير_سولفير` | `minizinc.solver.Solver` | دالة |
| `مينيزينك_سولفير_سولفير_اوتبوت_كونفيجوراتيون` | `minizinc.solver.Solver.output_configuration` | دالة |
| `مينيزينك_سولفير_سولفير_حمّل` | `minizinc.solver.Solver.load` | دالة |
| `مينيزينك_سولفير_سولفير_كونفيجوراتيون` | `minizinc.solver.Solver.configuration` | دالة |
| `مينيزينك_سولفير_سولفير_لوكوب` | `minizinc.solver.Solver.lookup` | دالة |
| `مينيزينك_موديل_موديل` | `minizinc.model.Model` | دالة |
| `مينيزينك_موديل_موديل_أضف_ملف` | `minizinc.model.Model.add_file` | دالة |
| `مينيزينك_موديل_موديل_أضف_نص` | `minizinc.model.Model.add_string` | دالة |
| `مينيزينك_موديل_ميثود` | `minizinc.model.Method` | دالة |
| `مينيزينك_موديل_ميثود_فروم_نص` | `minizinc.model.Method.from_string` | دالة |
| `مينيزينك_موديل_ونكنون_يكسبريسيون` | `minizinc.model.UnknownExpression` | دالة |
| `مينيزينك_نتيجة_ستاتوس` | `minizinc.result.Status` | دالة |
| `مينيزينك_نتيجة_ستاتوس_فروم_اوتبوت` | `minizinc.result.Status.from_output` | دالة |
| `مينيزينك_نتيجة_ستاتوس_فروم_نص` | `minizinc.result.Status.from_str` | دالة |
| `مينيزينك_نتيجة_ستاتوس_يملك_سولوتيون` | `minizinc.result.Status.has_solution` | دالة |
| `مينيزينك_نتيجة_ضبط_حالة` | `minizinc.result.set_stat` | دالة |
| `مينيزينك_نتيجة_نتيجة` | `minizinc.result.Result` | دالة |
| `مينيزينك_هيلبيرس_بيانات_كلاس` | `minizinc.helpers.DataClass` | دالة |
| `مينيزينك_هيلبيرس_تشيك_سولوتيون` | `minizinc.helpers.check_solution` | دالة |
| `مينيزينك_هيلبيرس_تشيك_نتيجة` | `minizinc.helpers.check_result` | دالة |
| `مينيزينك_هيلبيرس_مهلة_خطأ` | `minizinc.helpers.TimeoutError` | دالة |
| `مينيزينك_ينستانك_ينستانك` | `minizinc.instance.Instance` | دالة |
| `مينيزينك_ينستانك_ينستانك_أضف_ملف` | `minizinc.instance.Instance.add_file` | دالة |
| `مينيزينك_ينستانك_ينستانك_أضف_نص` | `minizinc.instance.Instance.add_string` | دالة |
| `مينيزينك_ينستانك_ينستانك_اناليس` | `minizinc.instance.Instance.analyse` | دالة |
| `مينيزينك_ينستانك_ينستانك_برانتش` | `minizinc.instance.Instance.branch` | دالة |
| `مينيزينك_ينستانك_ينستانك_ديفيرس_سولوتيونس` | `minizinc.instance.Instance.diverse_solutions` | دالة |
| `مينيزينك_ينستانك_ينستانك_سولف` | `minizinc.instance.Instance.solve` | دالة |
| `مينيزينك_ينستانك_ينستانك_سولف_اسينك` | `minizinc.instance.Instance.solve_async` | دالة |
| `مينيزينك_ينستانك_ينستانك_سولوتيونس` | `minizinc.instance.Instance.solutions` | دالة |
| `مينيزينك_ينستانك_ينستانك_فلات` | `minizinc.instance.Instance.flat` | دالة |
| `مينيزينك_ينستانك_ينستانك_فيليس` | `minizinc.instance.Instance.files` | دالة |
| `مينيزينك_دريفير_PIPE` | `minizinc.driver.PIPE` | ثابت |
| `مينيزينك_ينستانك_سيباراتور` | `minizinc.instance.SEPARATOR` | ثابت |
