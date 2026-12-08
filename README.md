# مكتبة splunk_app_packager للغة APL

مكتبة splunk_app_packager للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `splunk_app_packager`.

## التثبيت

```
عمار مكتبة تحميل splunk_app_packager
```

أو من داخل مشروعك:

```apl
استورد splunk_app_packager
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `splunk_app_packager`، فلازم تكون متسطبة:

```
pip install splunk_app_packager
```

## الكلمات اللي بتضيفها

**26 عنصراً عربياً** (الدوال: 26، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سبلونك_اب_باكاجير_اكس_سبلونك_ACS` | `splunk_app_packager.acs.SplunkACS` | دالة |
| `سبلونك_اب_باكاجير_اكس_سبلونك_ACS_تشيك_اب_يكسيستس` | `splunk_app_packager.acs.SplunkACS.check_app_exists` | دالة |
| `سبلونك_اب_باكاجير_اكس_سبلونك_ACS_جلب_اب_قائمة` | `splunk_app_packager.acs.SplunkACS.get_app_list` | دالة |
| `سبلونك_اب_باكاجير_اكس_سبلونك_ACS_ينستال_اب` | `splunk_app_packager.acs.SplunkACS.install_app` | دالة |
| `سبلونك_اب_باكاجير_باكاج_جيت_هاش` | `splunk_app_packager.package.git_hash` | دالة |
| `سبلونك_اب_باكاجير_باكاج_حدّث_جينجا_كونتيكست` | `splunk_app_packager.package.update_jinja_context` | دالة |
| `سبلونك_اب_باكاجير_باكاج_ريندير_تيمبلاتيس` | `splunk_app_packager.package.render_templates` | دالة |
| `سبلونك_اب_باكاجير_باكاج_سبلونك_اب_ينسبيكت` | `splunk_app_packager.package.SplunkAppInspect` | دالة |
| `سبلونك_اب_باكاجير_باكاج_سبلونك_اب_ينسبيكت_اكتب_عروض_فيليس` | `splunk_app_packager.package.SplunkAppInspect.write_views_files` | دالة |
| `سبلونك_اب_باكاجير_باكاج_سبلونك_اب_ينسبيكت_انتظار_فور_بروسيسينج` | `splunk_app_packager.package.SplunkAppInspect.wait_for_processing` | دالة |
| `سبلونك_اب_باكاجير_باكاج_سبلونك_اب_ينسبيكت_انسخ_اب` | `splunk_app_packager.package.SplunkAppInspect.copy_app` | دالة |
| `سبلونك_اب_باكاجير_باكاج_سبلونك_اب_ينسبيكت_باكاج_ثين_فاليدات` | `splunk_app_packager.package.SplunkAppInspect.package_then_validate` | دالة |
| `سبلونك_اب_باكاجير_باكاج_سبلونك_اب_ينسبيكت_بروسيس_كونف_ملف_تريبل_كوتيس` | `splunk_app_packager.package.SplunkAppInspect.process_conf_file_tripple_quotes` | دالة |
| `سبلونك_اب_باكاجير_باكاج_سبلونك_اب_ينسبيكت_جلب_ريبورت` | `splunk_app_packager.package.SplunkAppInspect.get_report` | دالة |
| `سبلونك_اب_باكاجير_باكاج_سبلونك_اب_ينسبيكت_ريبلاك_تريبل_كوتيس` | `splunk_app_packager.package.SplunkAppInspect.replace_tripple_quotes` | دالة |
| `سبلونك_اب_باكاجير_باكاج_سبلونك_اب_ينسبيكت_ريبورت` | `splunk_app_packager.package.SplunkAppInspectReport` | دالة |
| `سبلونك_اب_باكاجير_باكاج_سبلونك_اب_ينسبيكت_ريبورت_برينت_فيليد_تشيكس` | `splunk_app_packager.package.SplunkAppInspectReport.print_failed_checks` | دالة |
| `سبلونك_اب_باكاجير_باكاج_سبلونك_اب_ينسبيكت_ريبورت_برينت_مانوال_تشيكس` | `splunk_app_packager.package.SplunkAppInspectReport.print_manual_checks` | دالة |
| `سبلونك_اب_باكاجير_باكاج_سبلونك_اب_ينسبيكت_ريبورت_ريبورت_فاليد` | `splunk_app_packager.package.SplunkAppInspectReport.report_valid` | دالة |
| `سبلونك_اب_باكاجير_باكاج_سبلونك_اب_ينسبيكت_سوبميت_باكاج` | `splunk_app_packager.package.SplunkAppInspect.submit_package` | دالة |
| `سبلونك_اب_باكاجير_باكاج_سبلونك_اب_ينسبيكت_فاليدات_باكاج` | `splunk_app_packager.package.SplunkAppInspect.validate_package` | دالة |
| `سبلونك_اب_باكاجير_باكاج_سبلونك_اب_ينسبيكت_كونكات_كونف_فيليس` | `splunk_app_packager.package.SplunkAppInspect.concat_conf_files` | دالة |
| `سبلونك_اب_باكاجير_باكاج_سبلونك_اب_ينسبيكت_لوجين` | `splunk_app_packager.package.SplunkAppInspect.login` | دالة |
| `سبلونك_اب_باكاجير_باكاج_سبلونك_اب_ينسبيكت_ماك_تارفيل` | `splunk_app_packager.package.SplunkAppInspect.make_tarfile` | دالة |
| `سبلونك_اب_باكاجير_باكاج_سبلونك_اب_ينسبيكت_ينكريمينت_بويلد_أرقام` | `splunk_app_packager.package.SplunkAppInspect.increment_build_numbers` | دالة |
| `سبلونك_اب_باكاجير_جينجا_ريبلاك_قاموس_حمّل_إعداد_تومل` | `splunk_app_packager.jinja_replace_dict.load_config_toml` | دالة |
