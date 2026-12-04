"""مولّد تلقائياً — مكتبة cython_lint لـ APL.

مكتبة cython_lint للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cython_lint، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CYTHON_LINT_FUNCS = {
    "سيثون_لينت_سيثون_لينت_ترافيرس": "cython_lint.cython_lint.traverse",
    "سيثون_لينت_سيثون_لينت_توكين": "cython_lint.cython_lint.Token",
    "سيثون_لينت_سيثون_لينت_سانيتيس_ينبوت": "cython_lint.cython_lint.sanitise_input",
    "سيثون_لينت_سيثون_لينت_سيثون_بارس_خطأ": "cython_lint.cython_lint.CythonParseError",
    "سيثون_لينت_سيثون_لينت_سيثون_لينت_خطأ": "cython_lint.cython_lint.CythonLintError",
    "سيثون_لينت_سيثون_لينت_شاريد_حالة": "cython_lint.cython_lint.SharedState",
    "سيثون_لينت_سيثون_لينت_شاريد_حالة_ريجيستير_ديكلاراتيون": "cython_lint.cython_lint.SharedState.register_declaration",
    "سيثون_لينت_سيثون_لينت_شاريد_حالة_ريجيستير_ينلين_كفونكتيون": "cython_lint.cython_lint.SharedState.register_inline_cfunction",
    "سيثون_لينت_سيثون_لينت_شغّل_است_تشيكس": "cython_lint.cython_lint.run_ast_checks",
    "سيثون_لينت_سيثون_لينت_شغّل_بيكوديستيل": "cython_lint.cython_lint.run_pycodestyle",
    "سيثون_لينت_سيثون_لينت_فيسيت_فونكديف": "cython_lint.cython_lint.visit_funcdef",
    "سيثون_لينت_سيثون_لينت_فيسيت_قاموس_نود": "cython_lint.cython_lint.visit_dict_node",
    "سيثون_لينت_سيثون_لينت_فيسيت_كفارديف": "cython_lint.cython_lint.visit_cvardef",
    "سيثون_لينت_سيثون_لينت_مين": "cython_lint.cython_lint.main",
    "سيثون_لينت_سيثون_لينت_نود_بارينت": "cython_lint.cython_lint.NodeParent",
    "سيثون_لينت_سيثون_لينت_ير_مسج": "cython_lint.cython_lint.err_msg",
    "سيثون_لينت_نص_فيكسير_جلب_سطر_وفسيتس_حسب_سطر_نو": "cython_lint.string_fixer.get_line_offsets_by_line_no",
    "سيثون_لينت_نص_فيكسير_فيكس_سترينجس": "cython_lint.string_fixer.fix_strings",
    "سيثون_لينت_نص_فيكسير_مين": "cython_lint.string_fixer.main",
    "سيثون_لينت_نص_فيكسير_هاندل_طابق": "cython_lint.string_fixer.handle_match",
}

CYTHON_LINT_CONSTS = {
    "سيثون_لينت_سيثون_لينت_TYPE_تشيكينج": "cython_lint.cython_lint.TYPE_CHECKING",
    "سيثون_لينت_سيثون_لينت_براجما": "cython_lint.cython_lint.PRAGMA",
    "سيثون_لينت_سيثون_لينت_يكسكلوديس": "cython_lint.cython_lint.EXCLUDES",
    "سيثون_لينت_نص_فيكسير_TYPE_تشيكينج": "cython_lint.string_fixer.TYPE_CHECKING",
}

IMPORT_MODULES = ['cython_lint', 'cython_lint.cython_lint', 'cython_lint.string_fixer']
IMPORT_CHECK = r"(?<![\w.])(?:cython_lint)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CYTHON_LINT_HELP = [
    "# cython_lint - مكتبة cython_lint للغة APL",
]

_CYTHON_LINT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cython_lint_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CYTHON_LINT_CONSTS:
        return CYTHON_LINT_CONSTS[word]
    if word in CYTHON_LINT_FUNCS:
        return CYTHON_LINT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CYTHON_LINT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CYTHON_LINT_TOKEN.sub(_cython_lint_replace, text)
