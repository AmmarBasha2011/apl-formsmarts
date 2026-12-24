"""مولّد تلقائياً — مكتبة formsmarts لـ APL.

مكتبة formsmarts للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية formsmarts، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FORMSMARTS_FUNCS = {
    "فورمسمارتس_API_اوثينتيكاتور": "formsmarts.APIAuthenticator",
    "فورمسمارتس_API_اوثينتيكاتور_إنشاء_توكين": "formsmarts.APIAuthenticator.create_token",
    "فورمسمارتس_API_اوثينتيكاتور_إنشاء_نونك": "formsmarts.APIAuthenticator.create_nonce",
    "فورمسمارتس_API_اوثينتيكاتور_جلب_اكسيس_توكين": "formsmarts.APIAuthenticator.get_access_token",
    "فورمسمارتس_API_اوثينتيكاتور_جلب_اوثوريزاتيون_هيدير": "formsmarts.APIAuthenticator.get_authorization_header",
    "فورمسمارتس_API_اوثينتيكاتور_جلب_سينجل_وس_توكين": "formsmarts.APIAuthenticator.get_single_use_token",
    "فورمسمارتس_API_اوثينتيكاتور_فاليدات_اكاونت_يد": "formsmarts.APIAuthenticator.validate_account_id",
    "فورمسمارتس_API_خطأ": "formsmarts.APIError",
    "فورمسمارتس_API_ريكويست_خطأ": "formsmarts.APIRequestError",
    "فورمسمارتس_API_كونيكتيون_خطأ": "formsmarts.APIConnectionError",
    "فورمسمارتس_API_مهلة_خطأ": "formsmarts.APITimeoutError",
    "فورمسمارتس_CSD": "formsmarts.CSD",
    "فورمسمارتس_CSD_ينيت_كوديس": "formsmarts.CSD.init_codes",
    "فورمسمارتس_إلى_ديسيمال_اماونت": "formsmarts.to_decimal_amount",
    "فورمسمارتس_اوثينتيكاتور": "formsmarts.Authenticator",
    "فورمسمارتس_اوثينتيكاتور_بارس_اكاونت_يد": "formsmarts.Authenticator.parse_account_id",
    "فورمسمارتس_اوثينتيكاتور_بارس_اوثوريزاتيون_هيدير": "formsmarts.Authenticator.parse_authorization_header",
    "فورمسمارتس_اوثينتيكاتور_فيريفي_ريكويست": "formsmarts.Authenticator.verify_request",
    "فورمسمارتس_اوثينتيكاتيون_خطأ": "formsmarts.AuthenticationError",
    "فورمسمارتس_بارس_ابي_تاريخ_ووقت": "formsmarts.parse_api_datetime",
    "فورمسمارتس_بر_فيليد_فورم": "formsmarts.PreFilledForm",
    "فورمسمارتس_بر_فيليد_فورم_بر_فيل": "formsmarts.PreFilledForm.pre_fill",
    "فورمسمارتس_بر_فيليد_فورم_بويلد_سيجناتور": "formsmarts.PreFilledForm.build_signature",
    "فورمسمارتس_بر_فيليد_فورم_جلب_ورل": "formsmarts.PreFilledForm.get_url",
    "فورمسمارتس_بر_فيليد_فورم_فيلد_حسب_يد": "formsmarts.PreFilledForm.field_by_id",
    "فورمسمارتس_بر_فيليد_فورم_فيلدس_حسب_اسم": "formsmarts.PreFilledForm.fields_by_name",
    "فورمسمارتس_بر_فيليد_فورم_فيلدس_حسب_نوع": "formsmarts.PreFilledForm.fields_by_type",
    "فورمسمارتس_بولين": "formsmarts.Boolean",
    "فورمسمارتس_بولين_إلى_ابي_فال": "formsmarts.Boolean.to_api_val",
    "فورمسمارتس_بولين_إلى_تراد_فال": "formsmarts.Boolean.to_trad_val",
    "فورمسمارتس_بولين_هل_صحيح": "formsmarts.Boolean.is_true",
    "فورمسمارتس_تاريخ": "formsmarts.Date",
    "فورمسمارتس_جلب_سوبكلاسيس": "formsmarts.get_subclasses",
    "فورمسمارتس_جلب_فس_هوست": "formsmarts.get_fs_host",
    "فورمسمارتس_جلب_يسو_تاريخ": "formsmarts.get_iso_date",
    "فورمسمارتس_خيار": "formsmarts.Option",
    "فورمسمارتس_ريدونلي": "formsmarts.Readonly",
    "فورمسمارتس_ريفيسيون": "formsmarts.Revision",
    "فورمسمارتس_ريكويست": "formsmarts.Request",
    "فورمسمارتس_ريكويست_دو_ريكويست": "formsmarts.Request.do_request",
    "فورمسمارتس_سيجناتور": "formsmarts.Signature",
    "فورمسمارتس_سيجناتور_ريبلاك": "formsmarts.Signature.replace",
    "فورمسمارتس_ضبط_مهلة": "formsmarts.set_timeout",
    "فورمسمارتس_ضبط_وسير_اجينت": "formsmarts.set_user_agent",
    "فورمسمارتس_فورم": "formsmarts.Form",
    "فورمسمارتس_فورم_فيلد_حسب_يد": "formsmarts.Form.field_by_id",
    "فورمسمارتس_فورم_فيلدس_حسب_اسم": "formsmarts.Form.fields_by_name",
    "فورمسمارتس_فورم_فيلدس_حسب_نوع": "formsmarts.Form.fields_by_type",
    "فورمسمارتس_فورم_ينتري": "formsmarts.FormEntry",
    "فورمسمارتس_فورم_ينتري_أضف_تاج": "formsmarts.FormEntry.add_tag",
    "فورمسمارتس_فورم_ينتري_أضف_تاجس": "formsmarts.FormEntry.add_tags",
    "فورمسمارتس_فورم_ينتري_أضف_نوت": "formsmarts.FormEntry.add_note",
    "فورمسمارتس_فورم_ينتري_إنشاء": "formsmarts.FormEntry.create",
    "فورمسمارتس_فورم_ينتري_احذف_تاج": "formsmarts.FormEntry.remove_tag",
    "فورمسمارتس_فورم_ينتري_دونلود_بدف": "formsmarts.FormEntry.download_pdf",
    "فورمسمارتس_فورم_ينتري_ريبلي": "formsmarts.FormEntry.reply",
    "فورمسمارتس_فورم_ينتري_ريبلي_كل": "formsmarts.FormEntry.reply_all",
    "فورمسمارتس_فورم_ينتري_سوبميت": "formsmarts.FormEntry.submit",
    "فورمسمارتس_فورم_ينتري_سيرتش": "formsmarts.FormEntry.search",
    "فورمسمارتس_فورم_ينتري_سيرتش_حسب_داتيس": "formsmarts.FormEntry.search_by_dates",
    "فورمسمارتس_فورم_ينتري_شار": "formsmarts.FormEntry.share",
    "فورمسمارتس_فورم_ينتري_ضبط_اوثينتيكاتور": "formsmarts.FormEntry.set_authenticator",
    "فورمسمارتس_فورم_ينتري_فيتش": "formsmarts.FormEntry.fetch",
    "فورمسمارتس_فورم_ينتري_فيتش_باتش": "formsmarts.FormEntry.fetch_batch",
    "فورمسمارتس_فورم_ينتري_فيلد_حسب_يد": "formsmarts.FormEntry.field_by_id",
    "فورمسمارتس_فورم_ينتري_فيلدس_حسب_اسم": "formsmarts.FormEntry.fields_by_name",
    "فورمسمارتس_فورم_ينتري_فيلدس_حسب_نوع": "formsmarts.FormEntry.fields_by_type",
    "فورمسمارتس_فورم_ينفاليدات_ذاكرة_مؤقتة": "formsmarts.Form.invalidate_cache",
    "فورمسمارتس_فيلد": "formsmarts.Field",
    "فورمسمارتس_فيلد_ريفيسيونس": "formsmarts.Field.revisions",
    "فورمسمارتس_فيلد_ضبط_قيمة": "formsmarts.Field.set_value",
    "فورمسمارتس_فيلد_ضبط_ينتري": "formsmarts.Field.set_entry",
    "فورمسمارتس_كاونتري": "formsmarts.Country",
    "فورمسمارتس_نوت": "formsmarts.Note",
    "فورمسمارتس_نوت_احذف": "formsmarts.Note.delete",
    "فورمسمارتس_نوت_حدّث": "formsmarts.Note.update",
    "فورمسمارتس_نوت_فاليدات_نص": "formsmarts.Note.validate_text",
    "فورمسمارتس_نوت_فيتش": "formsmarts.Note.fetch",
    "فورمسمارتس_وبلود": "formsmarts.Upload",
    "فورمسمارتس_وبلود_اقرأ": "formsmarts.Upload.read",
    "فورمسمارتس_وبلود_دونلود": "formsmarts.Upload.download",
    "فورمسمارتس_وبلود_ريبلاك": "formsmarts.Upload.replace",
    "فورمسمارتس_وبلود_وبلود": "formsmarts.Upload.upload",
    "فورمسمارتس_ويبهوك_اوثينتيكاتور": "formsmarts.WebhookAuthenticator",
    "فورمسمارتس_ويبهوك_اوثينتيكاتور_فيريفي_ريكويست": "formsmarts.WebhookAuthenticator.verify_request",
    "فورمسمارتس_ويبهوك_ينتري": "formsmarts.WebhookEntry",
}

FORMSMARTS_CONSTS = {
    "فورمسمارتس_API_HOST": "formsmarts.API_HOST",
    "فورمسمارتس_API_اوثينتيكاتور_AUTH_هيدير": "formsmarts.APIAuthenticator.AUTH_HEADER",
    "فورمسمارتس_API_اوثينتيكاتور_AUTH_هيدير_ستشيم": "formsmarts.APIAuthenticator.AUTH_HEADER_SCHEME",
    "فورمسمارتس_API_اوثينتيكاتور_MIN_TTL": "formsmarts.APIAuthenticator.MIN_TTL",
    "فورمسمارتس_API_اوثينتيكاتور_TTL": "formsmarts.APIAuthenticator.TTL",
    "فورمسمارتس_API_اوثينتيكاتور_الجوريثم": "formsmarts.APIAuthenticator.ALGORITHM",
    "فورمسمارتس_API_اوثينتيكاتور_اودينك": "formsmarts.APIAuthenticator.AUDIENCE",
    "فورمسمارتس_API_اوثينتيكاتور_يسوير": "formsmarts.APIAuthenticator.ISSUER",
    "فورمسمارتس_CSD_سوبديفيسيونس_URL": "formsmarts.CSD.SUBDIVISIONS_URL",
    "فورمسمارتس_اوثينتيكاتور_AUTH_هيدير_ستشيم": "formsmarts.Authenticator.AUTH_HEADER_SCHEME",
    "فورمسمارتس_اوثينتيكاتور_AUTH_هيدير_ستشيم_LC": "formsmarts.Authenticator.AUTH_HEADER_SCHEME_LC",
    "فورمسمارتس_اوثينتيكاتور_CLOCK_SKEW": "formsmarts.Authenticator.CLOCK_SKEW",
    "فورمسمارتس_بر_فيليد_فورم_OTHER_رفك2396_CHARS": "formsmarts.PreFilledForm.OTHER_RFC2396_CHARS",
    "فورمسمارتس_بر_فيليد_فورم_PF_URL": "formsmarts.PreFilledForm.PF_URL",
    "فورمسمارتس_بر_فيليد_فورم_ريدونلي_PARAM": "formsmarts.PreFilledForm.READONLY_PARAM",
    "فورمسمارتس_ريفيسيون_DIFF_EQUAL": "formsmarts.Revision.DIFF_EQUAL",
    "فورمسمارتس_ريفيسيون_DIFF_أدرج": "formsmarts.Revision.DIFF_INSERT",
    "فورمسمارتس_ريفيسيون_DIFF_احذف": "formsmarts.Revision.DIFF_DELETE",
    "فورمسمارتس_ريكويست_RETRY_باكوف": "formsmarts.Request.RETRY_BACKOFF",
    "فورمسمارتس_ريكويست_ليبراري_USER_AGENT": "formsmarts.Request.LIBRARY_USER_AGENT",
    "فورمسمارتس_سيرفيك_HOST": "formsmarts.SERVICE_HOST",
    "فورمسمارتس_فورم_CACHE_TTL": "formsmarts.Form.CACHE_TTL",
    "فورمسمارتس_فورم_فيلدس_URL": "formsmarts.Form.FIELDS_URL",
    "فورمسمارتس_فورم_ينتري_API_RESP_LIMIT": "formsmarts.FormEntry.API_RESP_LIMIT",
    "فورمسمارتس_فورم_ينتري_BATCH_URL": "formsmarts.FormEntry.BATCH_URL",
    "فورمسمارتس_فورم_ينتري_ENTRY_URL": "formsmarts.FormEntry.ENTRY_URL",
    "فورمسمارتس_فورم_ينتري_MAX_SHARE_يميلس": "formsmarts.FormEntry.MAX_SHARE_EMAILS",
    "فورمسمارتس_فورم_ينتري_MAX_TAGS_PER_ريكويست": "formsmarts.FormEntry.MAX_TAGS_PER_REQUEST",
    "فورمسمارتس_فورم_ينتري_NOTES_MAX_وفسيت": "formsmarts.FormEntry.NOTES_MAX_OFFSET",
    "فورمسمارتس_فورم_ينتري_NOTES_PAGE_SIZE": "formsmarts.FormEntry.NOTES_PAGE_SIZE",
    "فورمسمارتس_فورم_ينتري_NOTES_URL": "formsmarts.FormEntry.NOTES_URL",
    "فورمسمارتس_فورم_ينتري_PDF_URL": "formsmarts.FormEntry.PDF_URL",
    "فورمسمارتس_فورم_ينتري_SHARE_URL": "formsmarts.FormEntry.SHARE_URL",
    "فورمسمارتس_فورم_ينتري_TAG_URL": "formsmarts.FormEntry.TAG_URL",
    "فورمسمارتس_فورم_ينتري_سوبميت_URL": "formsmarts.FormEntry.SUBMIT_URL",
    "فورمسمارتس_فورم_ينتري_سيرتش_BY_DATES_URL": "formsmarts.FormEntry.SEARCH_BY_DATES_URL",
    "فورمسمارتس_فورم_ينتري_سيرتش_RESP_LIMIT": "formsmarts.FormEntry.SEARCH_RESP_LIMIT",
    "فورمسمارتس_فورم_ينتري_سيرتش_URL": "formsmarts.FormEntry.SEARCH_URL",
    "فورمسمارتس_فيلد_ريفيسيون_URL": "formsmarts.Field.REVISION_URL",
    "فورمسمارتس_كاونتري_كاونتريس_URL": "formsmarts.Country.COUNTRIES_URL",
    "فورمسمارتس_نوت_API_اوثور": "formsmarts.Note.API_AUTHOR",
    "فورمسمارتس_نوت_MAX_طول": "formsmarts.Note.MAX_LENGTH",
    "فورمسمارتس_نوت_NOTE_URL": "formsmarts.Note.NOTE_URL",
    "فورمسمارتس_وبلود_DOWN_URL": "formsmarts.Upload.DOWN_URL",
    "فورمسمارتس_وبلود_UPL_URL": "formsmarts.Upload.UPL_URL",
    "فورمسمارتس_وبلود_اكسيس_URL": "formsmarts.Upload.ACCESS_URL",
    "فورمسمارتس_ويبهوك_اوثينتيكاتور_اودينك": "formsmarts.WebhookAuthenticator.AUDIENCE",
    "فورمسمارتس_ويبهوك_اوثينتيكاتور_يسوير": "formsmarts.WebhookAuthenticator.ISSUER",
}

IMPORT_MODULES = ['formsmarts']
IMPORT_CHECK = r"(?<![\w.])(?:formsmarts)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FORMSMARTS_HELP = [
    "# formsmarts - مكتبة formsmarts للغة APL",
]

_FORMSMARTS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _formsmarts_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FORMSMARTS_CONSTS:
        return FORMSMARTS_CONSTS[word]
    if word in FORMSMARTS_FUNCS:
        return FORMSMARTS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FORMSMARTS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FORMSMARTS_TOKEN.sub(_formsmarts_replace, text)
