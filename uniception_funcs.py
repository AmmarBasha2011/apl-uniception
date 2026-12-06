"""مولّد تلقائياً — مكتبة uniception لـ APL.

مكتبة uniception — مكتبة scripts للغة APL للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية scripts، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

UNICEPTION_FUNCS = {
    "سكريبتس_تزامن_سيت_دوكس_بارس_ارجس": "scripts.sync_site_docs.parse_args",
    "سكريبتس_تزامن_سيت_دوكس_بيثون_تولس": "scripts.sync_site_docs.python_tools",
    "سكريبتس_تزامن_سيت_دوكس_تزامن": "scripts.sync_site_docs.sync",
    "سكريبتس_تزامن_سيت_دوكس_تشانجيد_باجيس": "scripts.sync_site_docs.changed_pages",
    "سكريبتس_تزامن_سيت_دوكس_تشانجيد_تول_مودوليس": "scripts.sync_site_docs.changed_tool_modules",
    "سكريبتس_تزامن_سيت_دوكس_تشانجيد_سيت_فيليس": "scripts.sync_site_docs.changed_site_files",
    "سكريبتس_تزامن_سيت_دوكس_تول_دريفت": "scripts.sync_site_docs.tool_drift",
    "سكريبتس_تزامن_سيت_دوكس_جديد_ينف_فارس": "scripts.sync_site_docs.new_env_vars",
    "سكريبتس_تزامن_سيت_دوكس_جيت": "scripts.sync_site_docs.git",
    "سكريبتس_تزامن_سيت_دوكس_حدّث_فيرسيون_بين": "scripts.sync_site_docs.update_version_pin",
    "سكريبتس_تزامن_سيت_دوكس_ريسولف_بريفياوس_تاج": "scripts.sync_site_docs.resolve_previous_tag",
    "سكريبتس_تزامن_سيت_دوكس_ريسولف_سيت_ريبو": "scripts.sync_site_docs.resolve_site_repo",
    "سكريبتس_تزامن_سيت_دوكس_ريندير_ريبورت": "scripts.sync_site_docs.render_report",
    "سكريبتس_تزامن_سيت_دوكس_ستامب_تشانجيد_باجيس": "scripts.sync_site_docs.stamp_changed_pages",
    "سكريبتس_تزامن_سيت_دوكس_سيت_تولس": "scripts.sync_site_docs.site_tools",
    "سكريبتس_تزامن_سيت_دوكس_كنون_تول_ناميس": "scripts.sync_site_docs.known_tool_names",
    "سكريبتس_تزامن_سيت_دوكس_مين": "scripts.sync_site_docs.main",
    "سكريبتس_تزامن_سيت_دوكس_نيدس_ريفيو": "scripts.sync_site_docs.needs_review",
    "سكريبتس_تزامن_سيت_دوكس_وندوكومينتيد_عند_سيت": "scripts.sync_site_docs.undocumented_on_site",
    "سكريبتس_جينيرات_هتمل_فروم_جسون_جينيرات_هتمل_فروم_جسون": "scripts.generate_html_from_json.generate_html_from_json",
    "سكريبتس_جينيرات_هتمل_فروم_جسون_مين": "scripts.generate_html_from_json.main",
    "سكريبتس_علمي_اقرأ_رجب_تكست": "scripts.scientific.read_rgb_txt",
    "سكريبتس_علمي_بروسيس_ملف": "scripts.scientific.process_file",
    "سكريبتس_علمي_عشري_رجب_إلى_صحيح": "scripts.scientific.float_rgb_to_int",
}

UNICEPTION_CONSTS = {
    "سكريبتس_تزامن_سيت_دوكس_SITE_REPO_ENV": "scripts.sync_site_docs.SITE_REPO_ENV",
    "سكريبتس_تزامن_سيت_دوكس_TOOL_ينفينتوري_PAGE": "scripts.sync_site_docs.TOOL_INVENTORY_PAGE",
    "سكريبتس_تزامن_سيت_دوكس_سيرفيك_ROUTE": "scripts.sync_site_docs.SERVICE_ROUTE",
    "سكريبتس_تزامن_سيت_دوكس_يمبليسيت_TOOL_PARAM_سوفيكس": "scripts.sync_site_docs.IMPLICIT_TOOL_PARAM_SUFFIX",
    "سكريبتس_كونستانتس_SPEC_فيرسيون": "scripts.constants.SPEC_VERSION",
    "سكريبتس_كونستانتس_باكاج_NAME": "scripts.constants.PACKAGE_NAME",
    "سكريبتس_كونستانتس_ديفيلوبمينت_ستاتوس": "scripts.constants.DEVELOPMENT_STATUS",
    "سكريبتس_كونستانتس_كلينت_فيرسيون": "scripts.constants.CLIENT_VERSION",
    "سكريبتس_كونستانتس_كوبيرنيتيس_برانتش": "scripts.constants.KUBERNETES_BRANCH",
    "سكريبتس_كونستانتس_كوبيرنيتيس_كلينت_فيرسيون": "scripts.constants.KUBERNETES_CLIENT_VERSION",
}

IMPORT_MODULES = ['scripts', 'scripts.constants', 'scripts.generate_html_from_json', 'scripts.scientific', 'scripts.sync_site_docs']
IMPORT_CHECK = r"(?<![\w.])(?:scripts)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

UNICEPTION_HELP = [
    "# uniception - مكتبة uniception — مكتبة scripts للغة APL للغة APL",
]

_UNICEPTION_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _uniception_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in UNICEPTION_CONSTS:
        return UNICEPTION_CONSTS[word]
    if word in UNICEPTION_FUNCS:
        return UNICEPTION_FUNCS[word] + (open_paren or "")
    return match.group(0)


def UNICEPTION_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _UNICEPTION_TOKEN.sub(_uniception_replace, text)
