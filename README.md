# مكتبة cython_lint للغة APL

مكتبة cython_lint للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cython_lint`.

## التثبيت

```
عمار مكتبة تحميل cython_lint
```

أو من داخل مشروعك:

```apl
استورد cython_lint
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cython_lint`، فلازم تكون متسطبة:

```
pip install cython-lint
```

## الكلمات اللي بتضيفها

**24 عنصراً عربياً** (الدوال: 20، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سيثون_لينت_سيثون_لينت_ترافيرس` | `cython_lint.cython_lint.traverse` | دالة |
| `سيثون_لينت_سيثون_لينت_توكين` | `cython_lint.cython_lint.Token` | دالة |
| `سيثون_لينت_سيثون_لينت_سانيتيس_ينبوت` | `cython_lint.cython_lint.sanitise_input` | دالة |
| `سيثون_لينت_سيثون_لينت_سيثون_بارس_خطأ` | `cython_lint.cython_lint.CythonParseError` | دالة |
| `سيثون_لينت_سيثون_لينت_سيثون_لينت_خطأ` | `cython_lint.cython_lint.CythonLintError` | دالة |
| `سيثون_لينت_سيثون_لينت_شاريد_حالة` | `cython_lint.cython_lint.SharedState` | دالة |
| `سيثون_لينت_سيثون_لينت_شاريد_حالة_ريجيستير_ديكلاراتيون` | `cython_lint.cython_lint.SharedState.register_declaration` | دالة |
| `سيثون_لينت_سيثون_لينت_شاريد_حالة_ريجيستير_ينلين_كفونكتيون` | `cython_lint.cython_lint.SharedState.register_inline_cfunction` | دالة |
| `سيثون_لينت_سيثون_لينت_شغّل_است_تشيكس` | `cython_lint.cython_lint.run_ast_checks` | دالة |
| `سيثون_لينت_سيثون_لينت_شغّل_بيكوديستيل` | `cython_lint.cython_lint.run_pycodestyle` | دالة |
| `سيثون_لينت_سيثون_لينت_فيسيت_فونكديف` | `cython_lint.cython_lint.visit_funcdef` | دالة |
| `سيثون_لينت_سيثون_لينت_فيسيت_قاموس_نود` | `cython_lint.cython_lint.visit_dict_node` | دالة |
| `سيثون_لينت_سيثون_لينت_فيسيت_كفارديف` | `cython_lint.cython_lint.visit_cvardef` | دالة |
| `سيثون_لينت_سيثون_لينت_مين` | `cython_lint.cython_lint.main` | دالة |
| `سيثون_لينت_سيثون_لينت_نود_بارينت` | `cython_lint.cython_lint.NodeParent` | دالة |
| `سيثون_لينت_سيثون_لينت_ير_مسج` | `cython_lint.cython_lint.err_msg` | دالة |
| `سيثون_لينت_نص_فيكسير_جلب_سطر_وفسيتس_حسب_سطر_نو` | `cython_lint.string_fixer.get_line_offsets_by_line_no` | دالة |
| `سيثون_لينت_نص_فيكسير_فيكس_سترينجس` | `cython_lint.string_fixer.fix_strings` | دالة |
| `سيثون_لينت_نص_فيكسير_مين` | `cython_lint.string_fixer.main` | دالة |
| `سيثون_لينت_نص_فيكسير_هاندل_طابق` | `cython_lint.string_fixer.handle_match` | دالة |
| `سيثون_لينت_سيثون_لينت_TYPE_تشيكينج` | `cython_lint.cython_lint.TYPE_CHECKING` | ثابت |
| `سيثون_لينت_سيثون_لينت_براجما` | `cython_lint.cython_lint.PRAGMA` | ثابت |
| `سيثون_لينت_سيثون_لينت_يكسكلوديس` | `cython_lint.cython_lint.EXCLUDES` | ثابت |
| `سيثون_لينت_نص_فيكسير_TYPE_تشيكينج` | `cython_lint.string_fixer.TYPE_CHECKING` | ثابت |
