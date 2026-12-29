Last updated: 2026-12-06

# مكتبة uniception للغة APL

مكتبة scripts للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `scripts`.

## التثبيت

```
عمار مكتبة تحميل uniception
```

أو من داخل مشروعك:

```apl
استورد scripts
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `scripts`، فلازم تكون متسطبة:

```
pip install uniception
```

## الكلمات اللي بتضيفها

**34 عنصراً عربياً** (الدوال: 24، الثوابت: 10).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سكريبتس_تزامن_سيت_دوكس_بارس_ارجس` | `scripts.sync_site_docs.parse_args` | دالة |
| `سكريبتس_تزامن_سيت_دوكس_بيثون_تولس` | `scripts.sync_site_docs.python_tools` | دالة |
| `سكريبتس_تزامن_سيت_دوكس_تزامن` | `scripts.sync_site_docs.sync` | دالة |
| `سكريبتس_تزامن_سيت_دوكس_تشانجيد_باجيس` | `scripts.sync_site_docs.changed_pages` | دالة |
| `سكريبتس_تزامن_سيت_دوكس_تشانجيد_تول_مودوليس` | `scripts.sync_site_docs.changed_tool_modules` | دالة |
| `سكريبتس_تزامن_سيت_دوكس_تشانجيد_سيت_فيليس` | `scripts.sync_site_docs.changed_site_files` | دالة |
| `سكريبتس_تزامن_سيت_دوكس_تول_دريفت` | `scripts.sync_site_docs.tool_drift` | دالة |
| `سكريبتس_تزامن_سيت_دوكس_جديد_ينف_فارس` | `scripts.sync_site_docs.new_env_vars` | دالة |
| `سكريبتس_تزامن_سيت_دوكس_جيت` | `scripts.sync_site_docs.git` | دالة |
| `سكريبتس_تزامن_سيت_دوكس_حدّث_فيرسيون_بين` | `scripts.sync_site_docs.update_version_pin` | دالة |
| `سكريبتس_تزامن_سيت_دوكس_ريسولف_بريفياوس_تاج` | `scripts.sync_site_docs.resolve_previous_tag` | دالة |
| `سكريبتس_تزامن_سيت_دوكس_ريسولف_سيت_ريبو` | `scripts.sync_site_docs.resolve_site_repo` | دالة |
| `سكريبتس_تزامن_سيت_دوكس_ريندير_ريبورت` | `scripts.sync_site_docs.render_report` | دالة |
| `سكريبتس_تزامن_سيت_دوكس_ستامب_تشانجيد_باجيس` | `scripts.sync_site_docs.stamp_changed_pages` | دالة |
| `سكريبتس_تزامن_سيت_دوكس_سيت_تولس` | `scripts.sync_site_docs.site_tools` | دالة |
| `سكريبتس_تزامن_سيت_دوكس_كنون_تول_ناميس` | `scripts.sync_site_docs.known_tool_names` | دالة |
| `سكريبتس_تزامن_سيت_دوكس_مين` | `scripts.sync_site_docs.main` | دالة |
| `سكريبتس_تزامن_سيت_دوكس_نيدس_ريفيو` | `scripts.sync_site_docs.needs_review` | دالة |
| `سكريبتس_تزامن_سيت_دوكس_وندوكومينتيد_عند_سيت` | `scripts.sync_site_docs.undocumented_on_site` | دالة |
| `سكريبتس_جينيرات_هتمل_فروم_جسون_جينيرات_هتمل_فروم_جسون` | `scripts.generate_html_from_json.generate_html_from_json` | دالة |
| `سكريبتس_جينيرات_هتمل_فروم_جسون_مين` | `scripts.generate_html_from_json.main` | دالة |
| `سكريبتس_علمي_اقرأ_رجب_تكست` | `scripts.scientific.read_rgb_txt` | دالة |
| `سكريبتس_علمي_بروسيس_ملف` | `scripts.scientific.process_file` | دالة |
| `سكريبتس_علمي_عشري_رجب_إلى_صحيح` | `scripts.scientific.float_rgb_to_int` | دالة |
| `سكريبتس_تزامن_سيت_دوكس_SITE_REPO_ENV` | `scripts.sync_site_docs.SITE_REPO_ENV` | ثابت |
| `سكريبتس_تزامن_سيت_دوكس_TOOL_ينفينتوري_PAGE` | `scripts.sync_site_docs.TOOL_INVENTORY_PAGE` | ثابت |
| `سكريبتس_تزامن_سيت_دوكس_سيرفيك_ROUTE` | `scripts.sync_site_docs.SERVICE_ROUTE` | ثابت |
| `سكريبتس_تزامن_سيت_دوكس_يمبليسيت_TOOL_PARAM_سوفيكس` | `scripts.sync_site_docs.IMPLICIT_TOOL_PARAM_SUFFIX` | ثابت |
| `سكريبتس_كونستانتس_SPEC_فيرسيون` | `scripts.constants.SPEC_VERSION` | ثابت |
| `سكريبتس_كونستانتس_باكاج_NAME` | `scripts.constants.PACKAGE_NAME` | ثابت |
| `سكريبتس_كونستانتس_ديفيلوبمينت_ستاتوس` | `scripts.constants.DEVELOPMENT_STATUS` | ثابت |
| `سكريبتس_كونستانتس_كلينت_فيرسيون` | `scripts.constants.CLIENT_VERSION` | ثابت |
| `سكريبتس_كونستانتس_كوبيرنيتيس_برانتش` | `scripts.constants.KUBERNETES_BRANCH` | ثابت |
| `سكريبتس_كونستانتس_كوبيرنيتيس_كلينت_فيرسيون` | `scripts.constants.KUBERNETES_CLIENT_VERSION` | ثابت |
