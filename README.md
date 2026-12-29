Last updated: 2026-12-24

# مكتبة formsmarts للغة APL

مكتبة formsmarts للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `formsmarts`.

## التثبيت

```
عمار مكتبة تحميل formsmarts
```

أو من داخل مشروعك:

```apl
استورد formsmarts
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `formsmarts`، فلازم تكون متسطبة:

```
pip install formsmarts
```

## الكلمات اللي بتضيفها

**134 عنصراً عربياً** (الدوال: 86، الثوابت: 48).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فورمسمارتس_API_اوثينتيكاتور` | `formsmarts.APIAuthenticator` | دالة |
| `فورمسمارتس_API_اوثينتيكاتور_إنشاء_توكين` | `formsmarts.APIAuthenticator.create_token` | دالة |
| `فورمسمارتس_API_اوثينتيكاتور_إنشاء_نونك` | `formsmarts.APIAuthenticator.create_nonce` | دالة |
| `فورمسمارتس_API_اوثينتيكاتور_جلب_اكسيس_توكين` | `formsmarts.APIAuthenticator.get_access_token` | دالة |
| `فورمسمارتس_API_اوثينتيكاتور_جلب_اوثوريزاتيون_هيدير` | `formsmarts.APIAuthenticator.get_authorization_header` | دالة |
| `فورمسمارتس_API_اوثينتيكاتور_جلب_سينجل_وس_توكين` | `formsmarts.APIAuthenticator.get_single_use_token` | دالة |
| `فورمسمارتس_API_اوثينتيكاتور_فاليدات_اكاونت_يد` | `formsmarts.APIAuthenticator.validate_account_id` | دالة |
| `فورمسمارتس_API_خطأ` | `formsmarts.APIError` | دالة |
| `فورمسمارتس_API_ريكويست_خطأ` | `formsmarts.APIRequestError` | دالة |
| `فورمسمارتس_API_كونيكتيون_خطأ` | `formsmarts.APIConnectionError` | دالة |
| `فورمسمارتس_API_مهلة_خطأ` | `formsmarts.APITimeoutError` | دالة |
| `فورمسمارتس_CSD` | `formsmarts.CSD` | دالة |
| `فورمسمارتس_CSD_ينيت_كوديس` | `formsmarts.CSD.init_codes` | دالة |
| `فورمسمارتس_إلى_ديسيمال_اماونت` | `formsmarts.to_decimal_amount` | دالة |
| `فورمسمارتس_اوثينتيكاتور` | `formsmarts.Authenticator` | دالة |
| `فورمسمارتس_اوثينتيكاتور_بارس_اكاونت_يد` | `formsmarts.Authenticator.parse_account_id` | دالة |
| `فورمسمارتس_اوثينتيكاتور_بارس_اوثوريزاتيون_هيدير` | `formsmarts.Authenticator.parse_authorization_header` | دالة |
| `فورمسمارتس_اوثينتيكاتور_فيريفي_ريكويست` | `formsmarts.Authenticator.verify_request` | دالة |
| `فورمسمارتس_اوثينتيكاتيون_خطأ` | `formsmarts.AuthenticationError` | دالة |
| `فورمسمارتس_بارس_ابي_تاريخ_ووقت` | `formsmarts.parse_api_datetime` | دالة |
| `فورمسمارتس_بر_فيليد_فورم` | `formsmarts.PreFilledForm` | دالة |
| `فورمسمارتس_بر_فيليد_فورم_بر_فيل` | `formsmarts.PreFilledForm.pre_fill` | دالة |
| `فورمسمارتس_بر_فيليد_فورم_بويلد_سيجناتور` | `formsmarts.PreFilledForm.build_signature` | دالة |
| `فورمسمارتس_بر_فيليد_فورم_جلب_ورل` | `formsmarts.PreFilledForm.get_url` | دالة |
| `فورمسمارتس_بر_فيليد_فورم_فيلد_حسب_يد` | `formsmarts.PreFilledForm.field_by_id` | دالة |
| `فورمسمارتس_بر_فيليد_فورم_فيلدس_حسب_اسم` | `formsmarts.PreFilledForm.fields_by_name` | دالة |
| `فورمسمارتس_بر_فيليد_فورم_فيلدس_حسب_نوع` | `formsmarts.PreFilledForm.fields_by_type` | دالة |
| `فورمسمارتس_بولين` | `formsmarts.Boolean` | دالة |
| `فورمسمارتس_بولين_إلى_ابي_فال` | `formsmarts.Boolean.to_api_val` | دالة |
| `فورمسمارتس_بولين_إلى_تراد_فال` | `formsmarts.Boolean.to_trad_val` | دالة |
| `فورمسمارتس_بولين_هل_صحيح` | `formsmarts.Boolean.is_true` | دالة |
| `فورمسمارتس_تاريخ` | `formsmarts.Date` | دالة |
| `فورمسمارتس_جلب_سوبكلاسيس` | `formsmarts.get_subclasses` | دالة |
| `فورمسمارتس_جلب_فس_هوست` | `formsmarts.get_fs_host` | دالة |
| `فورمسمارتس_جلب_يسو_تاريخ` | `formsmarts.get_iso_date` | دالة |
| `فورمسمارتس_خيار` | `formsmarts.Option` | دالة |
| `فورمسمارتس_ريدونلي` | `formsmarts.Readonly` | دالة |
| `فورمسمارتس_ريفيسيون` | `formsmarts.Revision` | دالة |
| `فورمسمارتس_ريكويست` | `formsmarts.Request` | دالة |
| `فورمسمارتس_ريكويست_دو_ريكويست` | `formsmarts.Request.do_request` | دالة |
| `فورمسمارتس_سيجناتور` | `formsmarts.Signature` | دالة |
| `فورمسمارتس_سيجناتور_ريبلاك` | `formsmarts.Signature.replace` | دالة |
| `فورمسمارتس_ضبط_مهلة` | `formsmarts.set_timeout` | دالة |
| `فورمسمارتس_ضبط_وسير_اجينت` | `formsmarts.set_user_agent` | دالة |
| `فورمسمارتس_فورم` | `formsmarts.Form` | دالة |
| `فورمسمارتس_فورم_فيلد_حسب_يد` | `formsmarts.Form.field_by_id` | دالة |
| `فورمسمارتس_فورم_فيلدس_حسب_اسم` | `formsmarts.Form.fields_by_name` | دالة |
| `فورمسمارتس_فورم_فيلدس_حسب_نوع` | `formsmarts.Form.fields_by_type` | دالة |
| `فورمسمارتس_فورم_ينتري` | `formsmarts.FormEntry` | دالة |
| `فورمسمارتس_فورم_ينتري_أضف_تاج` | `formsmarts.FormEntry.add_tag` | دالة |
| `فورمسمارتس_فورم_ينتري_أضف_تاجس` | `formsmarts.FormEntry.add_tags` | دالة |
| `فورمسمارتس_فورم_ينتري_أضف_نوت` | `formsmarts.FormEntry.add_note` | دالة |
| `فورمسمارتس_فورم_ينتري_إنشاء` | `formsmarts.FormEntry.create` | دالة |
| `فورمسمارتس_فورم_ينتري_احذف_تاج` | `formsmarts.FormEntry.remove_tag` | دالة |
| `فورمسمارتس_فورم_ينتري_دونلود_بدف` | `formsmarts.FormEntry.download_pdf` | دالة |
| `فورمسمارتس_فورم_ينتري_ريبلي` | `formsmarts.FormEntry.reply` | دالة |
| `فورمسمارتس_فورم_ينتري_ريبلي_كل` | `formsmarts.FormEntry.reply_all` | دالة |
| `فورمسمارتس_فورم_ينتري_سوبميت` | `formsmarts.FormEntry.submit` | دالة |
| `فورمسمارتس_فورم_ينتري_سيرتش` | `formsmarts.FormEntry.search` | دالة |
| `فورمسمارتس_فورم_ينتري_سيرتش_حسب_داتيس` | `formsmarts.FormEntry.search_by_dates` | دالة |
| `فورمسمارتس_فورم_ينتري_شار` | `formsmarts.FormEntry.share` | دالة |
| `فورمسمارتس_فورم_ينتري_ضبط_اوثينتيكاتور` | `formsmarts.FormEntry.set_authenticator` | دالة |
| `فورمسمارتس_فورم_ينتري_فيتش` | `formsmarts.FormEntry.fetch` | دالة |
| `فورمسمارتس_فورم_ينتري_فيتش_باتش` | `formsmarts.FormEntry.fetch_batch` | دالة |
| `فورمسمارتس_فورم_ينتري_فيلد_حسب_يد` | `formsmarts.FormEntry.field_by_id` | دالة |
| `فورمسمارتس_فورم_ينتري_فيلدس_حسب_اسم` | `formsmarts.FormEntry.fields_by_name` | دالة |
| `فورمسمارتس_فورم_ينتري_فيلدس_حسب_نوع` | `formsmarts.FormEntry.fields_by_type` | دالة |
| `فورمسمارتس_فورم_ينفاليدات_ذاكرة_مؤقتة` | `formsmarts.Form.invalidate_cache` | دالة |
| `فورمسمارتس_فيلد` | `formsmarts.Field` | دالة |
| `فورمسمارتس_فيلد_ريفيسيونس` | `formsmarts.Field.revisions` | دالة |
| `فورمسمارتس_فيلد_ضبط_قيمة` | `formsmarts.Field.set_value` | دالة |
| `فورمسمارتس_فيلد_ضبط_ينتري` | `formsmarts.Field.set_entry` | دالة |
| `فورمسمارتس_كاونتري` | `formsmarts.Country` | دالة |
| `فورمسمارتس_نوت` | `formsmarts.Note` | دالة |
| `فورمسمارتس_نوت_احذف` | `formsmarts.Note.delete` | دالة |
| `فورمسمارتس_نوت_حدّث` | `formsmarts.Note.update` | دالة |
| `فورمسمارتس_نوت_فاليدات_نص` | `formsmarts.Note.validate_text` | دالة |
| `فورمسمارتس_نوت_فيتش` | `formsmarts.Note.fetch` | دالة |
| `فورمسمارتس_وبلود` | `formsmarts.Upload` | دالة |
| `فورمسمارتس_وبلود_اقرأ` | `formsmarts.Upload.read` | دالة |
| `فورمسمارتس_وبلود_دونلود` | `formsmarts.Upload.download` | دالة |
| `فورمسمارتس_وبلود_ريبلاك` | `formsmarts.Upload.replace` | دالة |
| `فورمسمارتس_وبلود_وبلود` | `formsmarts.Upload.upload` | دالة |
| `فورمسمارتس_ويبهوك_اوثينتيكاتور` | `formsmarts.WebhookAuthenticator` | دالة |
| `فورمسمارتس_ويبهوك_اوثينتيكاتور_فيريفي_ريكويست` | `formsmarts.WebhookAuthenticator.verify_request` | دالة |
| `فورمسمارتس_ويبهوك_ينتري` | `formsmarts.WebhookEntry` | دالة |
| `فورمسمارتس_API_HOST` | `formsmarts.API_HOST` | ثابت |
| `فورمسمارتس_API_اوثينتيكاتور_AUTH_هيدير` | `formsmarts.APIAuthenticator.AUTH_HEADER` | ثابت |
| `فورمسمارتس_API_اوثينتيكاتور_AUTH_هيدير_ستشيم` | `formsmarts.APIAuthenticator.AUTH_HEADER_SCHEME` | ثابت |
| `فورمسمارتس_API_اوثينتيكاتور_MIN_TTL` | `formsmarts.APIAuthenticator.MIN_TTL` | ثابت |
| `فورمسمارتس_API_اوثينتيكاتور_TTL` | `formsmarts.APIAuthenticator.TTL` | ثابت |
| `فورمسمارتس_API_اوثينتيكاتور_الجوريثم` | `formsmarts.APIAuthenticator.ALGORITHM` | ثابت |
| `فورمسمارتس_API_اوثينتيكاتور_اودينك` | `formsmarts.APIAuthenticator.AUDIENCE` | ثابت |
| `فورمسمارتس_API_اوثينتيكاتور_يسوير` | `formsmarts.APIAuthenticator.ISSUER` | ثابت |
| `فورمسمارتس_CSD_سوبديفيسيونس_URL` | `formsmarts.CSD.SUBDIVISIONS_URL` | ثابت |
| `فورمسمارتس_اوثينتيكاتور_AUTH_هيدير_ستشيم` | `formsmarts.Authenticator.AUTH_HEADER_SCHEME` | ثابت |
| `فورمسمارتس_اوثينتيكاتور_AUTH_هيدير_ستشيم_LC` | `formsmarts.Authenticator.AUTH_HEADER_SCHEME_LC` | ثابت |
| `فورمسمارتس_اوثينتيكاتور_CLOCK_SKEW` | `formsmarts.Authenticator.CLOCK_SKEW` | ثابت |
| `فورمسمارتس_بر_فيليد_فورم_OTHER_رفك2396_CHARS` | `formsmarts.PreFilledForm.OTHER_RFC2396_CHARS` | ثابت |
| `فورمسمارتس_بر_فيليد_فورم_PF_URL` | `formsmarts.PreFilledForm.PF_URL` | ثابت |
| `فورمسمارتس_بر_فيليد_فورم_ريدونلي_PARAM` | `formsmarts.PreFilledForm.READONLY_PARAM` | ثابت |
| `فورمسمارتس_ريفيسيون_DIFF_EQUAL` | `formsmarts.Revision.DIFF_EQUAL` | ثابت |
| `فورمسمارتس_ريفيسيون_DIFF_أدرج` | `formsmarts.Revision.DIFF_INSERT` | ثابت |
| `فورمسمارتس_ريفيسيون_DIFF_احذف` | `formsmarts.Revision.DIFF_DELETE` | ثابت |
| `فورمسمارتس_ريكويست_RETRY_باكوف` | `formsmarts.Request.RETRY_BACKOFF` | ثابت |
| `فورمسمارتس_ريكويست_ليبراري_USER_AGENT` | `formsmarts.Request.LIBRARY_USER_AGENT` | ثابت |
| `فورمسمارتس_سيرفيك_HOST` | `formsmarts.SERVICE_HOST` | ثابت |
| `فورمسمارتس_فورم_CACHE_TTL` | `formsmarts.Form.CACHE_TTL` | ثابت |
| `فورمسمارتس_فورم_فيلدس_URL` | `formsmarts.Form.FIELDS_URL` | ثابت |
| `فورمسمارتس_فورم_ينتري_API_RESP_LIMIT` | `formsmarts.FormEntry.API_RESP_LIMIT` | ثابت |
| `فورمسمارتس_فورم_ينتري_BATCH_URL` | `formsmarts.FormEntry.BATCH_URL` | ثابت |
| `فورمسمارتس_فورم_ينتري_ENTRY_URL` | `formsmarts.FormEntry.ENTRY_URL` | ثابت |
| `فورمسمارتس_فورم_ينتري_MAX_SHARE_يميلس` | `formsmarts.FormEntry.MAX_SHARE_EMAILS` | ثابت |
| `فورمسمارتس_فورم_ينتري_MAX_TAGS_PER_ريكويست` | `formsmarts.FormEntry.MAX_TAGS_PER_REQUEST` | ثابت |
| `فورمسمارتس_فورم_ينتري_NOTES_MAX_وفسيت` | `formsmarts.FormEntry.NOTES_MAX_OFFSET` | ثابت |
| `فورمسمارتس_فورم_ينتري_NOTES_PAGE_SIZE` | `formsmarts.FormEntry.NOTES_PAGE_SIZE` | ثابت |
| `فورمسمارتس_فورم_ينتري_NOTES_URL` | `formsmarts.FormEntry.NOTES_URL` | ثابت |
| `فورمسمارتس_فورم_ينتري_PDF_URL` | `formsmarts.FormEntry.PDF_URL` | ثابت |
| `فورمسمارتس_فورم_ينتري_SHARE_URL` | `formsmarts.FormEntry.SHARE_URL` | ثابت |
| `فورمسمارتس_فورم_ينتري_TAG_URL` | `formsmarts.FormEntry.TAG_URL` | ثابت |
| `فورمسمارتس_فورم_ينتري_سوبميت_URL` | `formsmarts.FormEntry.SUBMIT_URL` | ثابت |
| `فورمسمارتس_فورم_ينتري_سيرتش_BY_DATES_URL` | `formsmarts.FormEntry.SEARCH_BY_DATES_URL` | ثابت |
| `فورمسمارتس_فورم_ينتري_سيرتش_RESP_LIMIT` | `formsmarts.FormEntry.SEARCH_RESP_LIMIT` | ثابت |
| `فورمسمارتس_فورم_ينتري_سيرتش_URL` | `formsmarts.FormEntry.SEARCH_URL` | ثابت |
| `فورمسمارتس_فيلد_ريفيسيون_URL` | `formsmarts.Field.REVISION_URL` | ثابت |
| `فورمسمارتس_كاونتري_كاونتريس_URL` | `formsmarts.Country.COUNTRIES_URL` | ثابت |
| `فورمسمارتس_نوت_API_اوثور` | `formsmarts.Note.API_AUTHOR` | ثابت |
| `فورمسمارتس_نوت_MAX_طول` | `formsmarts.Note.MAX_LENGTH` | ثابت |
| `فورمسمارتس_نوت_NOTE_URL` | `formsmarts.Note.NOTE_URL` | ثابت |
| `فورمسمارتس_وبلود_DOWN_URL` | `formsmarts.Upload.DOWN_URL` | ثابت |
| `فورمسمارتس_وبلود_UPL_URL` | `formsmarts.Upload.UPL_URL` | ثابت |
| `فورمسمارتس_وبلود_اكسيس_URL` | `formsmarts.Upload.ACCESS_URL` | ثابت |
| `فورمسمارتس_ويبهوك_اوثينتيكاتور_اودينك` | `formsmarts.WebhookAuthenticator.AUDIENCE` | ثابت |
| `فورمسمارتس_ويبهوك_اوثينتيكاتور_يسوير` | `formsmarts.WebhookAuthenticator.ISSUER` | ثابت |
