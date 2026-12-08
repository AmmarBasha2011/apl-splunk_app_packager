"""مولّد تلقائياً — مكتبة splunk_app_packager لـ APL.

مكتبة splunk_app_packager للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية splunk_app_packager، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SPLUNK_APP_PACKAGER_FUNCS = {
    "سبلونك_اب_باكاجير_اكس_سبلونك_ACS": "splunk_app_packager.acs.SplunkACS",
    "سبلونك_اب_باكاجير_اكس_سبلونك_ACS_تشيك_اب_يكسيستس": "splunk_app_packager.acs.SplunkACS.check_app_exists",
    "سبلونك_اب_باكاجير_اكس_سبلونك_ACS_جلب_اب_قائمة": "splunk_app_packager.acs.SplunkACS.get_app_list",
    "سبلونك_اب_باكاجير_اكس_سبلونك_ACS_ينستال_اب": "splunk_app_packager.acs.SplunkACS.install_app",
    "سبلونك_اب_باكاجير_باكاج_جيت_هاش": "splunk_app_packager.package.git_hash",
    "سبلونك_اب_باكاجير_باكاج_حدّث_جينجا_كونتيكست": "splunk_app_packager.package.update_jinja_context",
    "سبلونك_اب_باكاجير_باكاج_ريندير_تيمبلاتيس": "splunk_app_packager.package.render_templates",
    "سبلونك_اب_باكاجير_باكاج_سبلونك_اب_ينسبيكت": "splunk_app_packager.package.SplunkAppInspect",
    "سبلونك_اب_باكاجير_باكاج_سبلونك_اب_ينسبيكت_اكتب_عروض_فيليس": "splunk_app_packager.package.SplunkAppInspect.write_views_files",
    "سبلونك_اب_باكاجير_باكاج_سبلونك_اب_ينسبيكت_انتظار_فور_بروسيسينج": "splunk_app_packager.package.SplunkAppInspect.wait_for_processing",
    "سبلونك_اب_باكاجير_باكاج_سبلونك_اب_ينسبيكت_انسخ_اب": "splunk_app_packager.package.SplunkAppInspect.copy_app",
    "سبلونك_اب_باكاجير_باكاج_سبلونك_اب_ينسبيكت_باكاج_ثين_فاليدات": "splunk_app_packager.package.SplunkAppInspect.package_then_validate",
    "سبلونك_اب_باكاجير_باكاج_سبلونك_اب_ينسبيكت_بروسيس_كونف_ملف_تريبل_كوتيس": "splunk_app_packager.package.SplunkAppInspect.process_conf_file_tripple_quotes",
    "سبلونك_اب_باكاجير_باكاج_سبلونك_اب_ينسبيكت_جلب_ريبورت": "splunk_app_packager.package.SplunkAppInspect.get_report",
    "سبلونك_اب_باكاجير_باكاج_سبلونك_اب_ينسبيكت_ريبلاك_تريبل_كوتيس": "splunk_app_packager.package.SplunkAppInspect.replace_tripple_quotes",
    "سبلونك_اب_باكاجير_باكاج_سبلونك_اب_ينسبيكت_ريبورت": "splunk_app_packager.package.SplunkAppInspectReport",
    "سبلونك_اب_باكاجير_باكاج_سبلونك_اب_ينسبيكت_ريبورت_برينت_فيليد_تشيكس": "splunk_app_packager.package.SplunkAppInspectReport.print_failed_checks",
    "سبلونك_اب_باكاجير_باكاج_سبلونك_اب_ينسبيكت_ريبورت_برينت_مانوال_تشيكس": "splunk_app_packager.package.SplunkAppInspectReport.print_manual_checks",
    "سبلونك_اب_باكاجير_باكاج_سبلونك_اب_ينسبيكت_ريبورت_ريبورت_فاليد": "splunk_app_packager.package.SplunkAppInspectReport.report_valid",
    "سبلونك_اب_باكاجير_باكاج_سبلونك_اب_ينسبيكت_سوبميت_باكاج": "splunk_app_packager.package.SplunkAppInspect.submit_package",
    "سبلونك_اب_باكاجير_باكاج_سبلونك_اب_ينسبيكت_فاليدات_باكاج": "splunk_app_packager.package.SplunkAppInspect.validate_package",
    "سبلونك_اب_باكاجير_باكاج_سبلونك_اب_ينسبيكت_كونكات_كونف_فيليس": "splunk_app_packager.package.SplunkAppInspect.concat_conf_files",
    "سبلونك_اب_باكاجير_باكاج_سبلونك_اب_ينسبيكت_لوجين": "splunk_app_packager.package.SplunkAppInspect.login",
    "سبلونك_اب_باكاجير_باكاج_سبلونك_اب_ينسبيكت_ماك_تارفيل": "splunk_app_packager.package.SplunkAppInspect.make_tarfile",
    "سبلونك_اب_باكاجير_باكاج_سبلونك_اب_ينسبيكت_ينكريمينت_بويلد_أرقام": "splunk_app_packager.package.SplunkAppInspect.increment_build_numbers",
    "سبلونك_اب_باكاجير_جينجا_ريبلاك_قاموس_حمّل_إعداد_تومل": "splunk_app_packager.jinja_replace_dict.load_config_toml",
}

SPLUNK_APP_PACKAGER_CONSTS = {
}

IMPORT_MODULES = ['splunk_app_packager', 'splunk_app_packager.acs', 'splunk_app_packager.jinja_replace_dict', 'splunk_app_packager.package']
IMPORT_CHECK = r"(?<![\w.])(?:splunk_app_packager)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SPLUNK_APP_PACKAGER_HELP = [
    "# splunk_app_packager - مكتبة splunk_app_packager للغة APL",
]

_SPLUNK_APP_PACKAGER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _splunk_app_packager_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SPLUNK_APP_PACKAGER_CONSTS:
        return SPLUNK_APP_PACKAGER_CONSTS[word]
    if word in SPLUNK_APP_PACKAGER_FUNCS:
        return SPLUNK_APP_PACKAGER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SPLUNK_APP_PACKAGER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SPLUNK_APP_PACKAGER_TOKEN.sub(_splunk_app_packager_replace, text)
