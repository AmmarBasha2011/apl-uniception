"""مولّد تلقائياً — مكتبة uniception لـ APL.

مكتبة scripts للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية scripts، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

UNICEPTION_FUNCS = {
    "سكريبتس_بريبار_وفلين_ينستال_إنشاء_ريكويريمينتس_فيليس": "scripts.prepare_offline_install.create_requirements_files",
    "سكريبتس_بريبار_وفلين_ينستال_إنشاء_وفلين_ريكويريمينتس": "scripts.prepare_offline_install.create_offline_requirements",
    "سكريبتس_بريبار_وفلين_ينستال_إنشاء_وفلين_ينستالاتيون_فيليس": "scripts.prepare_offline_install.create_offline_installation_files",
    "سكريبتس_بريبار_وفلين_ينستال_دونلود_وهيلس": "scripts.prepare_offline_install.download_wheels",
    "سكريبتس_بريبار_وفلين_ينستال_مين": "scripts.prepare_offline_install.main",
    "سكريبتس_تشيك_ديبيندينسيس_تشيك_ديبيندينسيس": "scripts.check_dependencies.check_dependencies",
    "سكريبتس_تشيك_ديبيندينسيس_مين": "scripts.check_dependencies.main",
    "سكريبتس_دونلود_تشيكبوينتس_مين": "scripts.download_checkpoints.main",
    "سكريبتس_فاليدات_ينستالاتيون_تشيك_باكاج_ينستالاتيون": "scripts.validate_installation.check_package_installation",
    "سكريبتس_فاليدات_ينستالاتيون_تشيك_ديبيندينسيس": "scripts.validate_installation.check_dependencies",
    "سكريبتس_فاليدات_ينستالاتيون_تشيك_كروكو_روب": "scripts.validate_installation.check_croco_rope",
    "سكريبتس_فاليدات_ينستالاتيون_تشيك_كودا_سوبورت": "scripts.validate_installation.check_cuda_support",
    "سكريبتس_فاليدات_ينستالاتيون_تشيك_ملف_ستروكتور": "scripts.validate_installation.check_file_structure",
    "سكريبتس_فاليدات_ينستالاتيون_تشيك_موديل_افيلابيليتي": "scripts.validate_installation.check_model_availability",
    "سكريبتس_فاليدات_ينستالاتيون_مين": "scripts.validate_installation.main",
    "سكريبتس_كونفيرت_دينو_إلى_معلومات_شارينج_جلب_بارسير": "scripts.convert_dino_to_info_sharing.get_parser",
    "سكريبتس_كونفيرت_دينو_إلى_معلومات_شارينج_فيريفي": "scripts.convert_dino_to_info_sharing.verify",
    "سكريبتس_كونفيرت_دينو_إلى_معلومات_شارينج_مين": "scripts.convert_dino_to_info_sharing.main",
    "سكريبتس_ينستال_كروكو_روب_مين": "scripts.install_croco_rope.main",
    "سكريبتس_ينستال_كروكو_روب_ينستال_كروكو_روب": "scripts.install_croco_rope.install_croco_rope",
}

UNICEPTION_CONSTS = {
}

IMPORT_MODULES = ['scripts', 'scripts.check_dependencies', 'scripts.convert_dino_to_info_sharing', 'scripts.download_checkpoints', 'scripts.install_croco_rope', 'scripts.prepare_offline_install', 'scripts.validate_installation']
IMPORT_CHECK = r"(?<![\w.])(?:scripts)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

UNICEPTION_HELP = [
    "# uniception - مكتبة scripts للغة APL",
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
