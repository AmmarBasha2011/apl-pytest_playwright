"""مولّد تلقائياً — مكتبة pytest_playwright لـ APL.

مكتبة pytest_playwright للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_playwright، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_PLAYWRIGHT_FUNCS = {
    "بيتيست_بليوريغت_بيتيست_بليوريغت_إنشاء_كونتيكست_رد_نداء": "pytest_playwright.pytest_playwright.CreateContextCallback",
    "بيتيست_بليوريغت_بيتيست_بليوريغت_ارتيفاكتس_ريكوردير": "pytest_playwright.pytest_playwright.ArtifactsRecorder",
    "بيتيست_بليوريغت_بيتيست_بليوريغت_ارتيفاكتس_ريكوردير_إيقاف_ابي_ريكويست_تراسينج": "pytest_playwright.pytest_playwright.ArtifactsRecorder.stop_api_request_tracing",
    "بيتيست_بليوريغت_بيتيست_بليوريغت_ارتيفاكتس_ريكوردير_بدء_ابي_ريكويست_تراسينج": "pytest_playwright.pytest_playwright.ArtifactsRecorder.start_api_request_tracing",
    "بيتيست_بليوريغت_بيتيست_بليوريغت_ارتيفاكتس_ريكوردير_ديد_فينيش_تيست": "pytest_playwright.pytest_playwright.ArtifactsRecorder.did_finish_test",
    "بيتيست_بليوريغت_بيتيست_بليوريغت_ارتيفاكتس_ريكوردير_عند_ديد_إنشاء_بروسير_كونتيكست": "pytest_playwright.pytest_playwright.ArtifactsRecorder.on_did_create_browser_context",
    "بيتيست_بليوريغت_بيتيست_بليوريغت_ارتيفاكتس_ريكوردير_عند_ويل_أغلق_بروسير_كونتيكست": "pytest_playwright.pytest_playwright.ArtifactsRecorder.on_will_close_browser_context",
    "بيتيست_بليوريغت_بيتيست_بليوريغت_ارتيفاكتس_ريكوردير_عند_ويل_ديسبوس_ابي_ريكويست_كونتيكست": "pytest_playwright.pytest_playwright.ArtifactsRecorder.on_will_dispose_api_request_context",
    "بيتيست_بليوريغت_بيتيست_بليوريغت_ارتيفاكتس_ريكوردير_كوليكت_فيديوس": "pytest_playwright.pytest_playwright.ArtifactsRecorder.collect_videos",
    "بيتيست_بليوريغت_بيتيست_بليوريغت_بيتيست_ادوبتيون": "pytest_playwright.pytest_playwright.pytest_addoption",
    "بيتيست_بليوريغت_بيتيست_بليوريغت_بيتيست_جينيرات_تيستس": "pytest_playwright.pytest_playwright.pytest_generate_tests",
    "بيتيست_بليوريغت_بيتيست_بليوريغت_بيتيست_حمّل_ينيتيال_كونفتيستس": "pytest_playwright.pytest_playwright.pytest_load_initial_conftests",
    "بيتيست_بليوريغت_بيتيست_بليوريغت_بيتيست_رونتيست_استدعاء": "pytest_playwright.pytest_playwright.pytest_runtest_call",
    "بيتيست_بليوريغت_بيتيست_بليوريغت_بيتيست_رونتيست_سيتوب": "pytest_playwright.pytest_playwright.pytest_runtest_setup",
    "بيتيست_بليوريغت_بيتيست_بليوريغت_بيتيست_رونتيست_ماكيريبورت": "pytest_playwright.pytest_playwright.pytest_runtest_makereport",
    "بيتيست_بليوريغت_بيتيست_بليوريغت_بيتيست_كونفيجور": "pytest_playwright.pytest_playwright.pytest_configure",
}

PYTEST_PLAYWRIGHT_CONSTS = {
    "بيتيست_بليوريغت_بيتيست_بليوريغت_PW_ASYNC_كانونيكال_NAME": "pytest_playwright.pytest_playwright.PW_ASYNC_CANONICAL_NAME",
    "بيتيست_بليوريغت_بيتيست_بليوريغت_بلوجين_ينكومباتيبل_ميساج": "pytest_playwright.pytest_playwright.PLUGIN_INCOMPATIBLE_MESSAGE",
    "بيتيست_بليوريغت_بيتيست_بليوريغت_فسكود_بيثون_يكستينسيون_ID": "pytest_playwright.pytest_playwright.VSCODE_PYTHON_EXTENSION_ID",
}

IMPORT_MODULES = ['pytest_playwright', 'pytest_playwright.pytest_playwright']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_playwright)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_PLAYWRIGHT_HELP = [
    "# pytest_playwright - مكتبة pytest_playwright للغة APL",
]

_PYTEST_PLAYWRIGHT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_playwright_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_PLAYWRIGHT_CONSTS:
        return PYTEST_PLAYWRIGHT_CONSTS[word]
    if word in PYTEST_PLAYWRIGHT_FUNCS:
        return PYTEST_PLAYWRIGHT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_PLAYWRIGHT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_PLAYWRIGHT_TOKEN.sub(_pytest_playwright_replace, text)
