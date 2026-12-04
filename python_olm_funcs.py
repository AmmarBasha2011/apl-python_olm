"""مولّد تلقائياً — مكتبة python_olm لـ APL.

مكتبة olm للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية olm، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHON_OLM_FUNCS = {
    "ولم_اكاونت_اكاونت": "olm.account.Account",
    "ولم_اكاونت_اكاونت_احذف_واحد_وقت_مفاتيح": "olm.account.Account.remove_one_time_keys",
    "ولم_اكاونت_اكاونت_بيكل": "olm.account.Account.pickle",
    "ولم_اكاونت_اكاونت_جينيرات_فالباك_مفتاح": "olm.account.Account.generate_fallback_key",
    "ولم_اكاونت_اكاونت_جينيرات_واحد_وقت_مفاتيح": "olm.account.Account.generate_one_time_keys",
    "ولم_اكاونت_اكاونت_سيجن": "olm.account.Account.sign",
    "ولم_اكاونت_اكاونت_فروم_بيكل": "olm.account.Account.from_pickle",
    "ولم_اكاونت_اكاونت_فورجيت_ولد_فالباك_مفتاح": "olm.account.Account.forget_old_fallback_key",
    "ولم_اكاونت_اكاونت_مارك_مفاتيح_اس_بوبليشيد": "olm.account.Account.mark_keys_as_published",
    "ولم_اكاونت_ولم_اكاونت_خطأ": "olm.account.OlmAccountError",
    "ولم_بك_بك_ديكريبتيون": "olm.pk.PkDecryption",
    "ولم_بك_بك_ديكريبتيون_بيكل": "olm.pk.PkDecryption.pickle",
    "ولم_بك_بك_ديكريبتيون_خطأ": "olm.pk.PkDecryptionError",
    "ولم_بك_بك_ديكريبتيون_ديكريبت": "olm.pk.PkDecryption.decrypt",
    "ولم_بك_بك_ديكريبتيون_فروم_بيكل": "olm.pk.PkDecryption.from_pickle",
    "ولم_بك_بك_سيجنينج": "olm.pk.PkSigning",
    "ولم_بك_بك_سيجنينج_جينيرات_سيد": "olm.pk.PkSigning.generate_seed",
    "ولم_بك_بك_سيجنينج_خطأ": "olm.pk.PkSigningError",
    "ولم_بك_بك_سيجنينج_سيجن": "olm.pk.PkSigning.sign",
    "ولم_بك_بك_ميساج": "olm.pk.PkMessage",
    "ولم_بك_بك_ينكريبتيون": "olm.pk.PkEncryption",
    "ولم_بك_بك_ينكريبتيون_خطأ": "olm.pk.PkEncryptionError",
    "ولم_بك_بك_ينكريبتيون_ينكريبت": "olm.pk.PkEncryption.encrypt",
    "ولم_جمّع_سيسيون_اوتباوند_جمّع_سيسيون": "olm.group_session.OutboundGroupSession",
    "ولم_جمّع_سيسيون_اوتباوند_جمّع_سيسيون_بيكل": "olm.group_session.OutboundGroupSession.pickle",
    "ولم_جمّع_سيسيون_اوتباوند_جمّع_سيسيون_فروم_بيكل": "olm.group_session.OutboundGroupSession.from_pickle",
    "ولم_جمّع_سيسيون_اوتباوند_جمّع_سيسيون_ينكريبت": "olm.group_session.OutboundGroupSession.encrypt",
    "ولم_جمّع_سيسيون_ولم_جمّع_سيسيون_خطأ": "olm.group_session.OlmGroupSessionError",
    "ولم_جمّع_سيسيون_ينباوند_جمّع_سيسيون": "olm.group_session.InboundGroupSession",
    "ولم_جمّع_سيسيون_ينباوند_جمّع_سيسيون_بيكل": "olm.group_session.InboundGroupSession.pickle",
    "ولم_جمّع_سيسيون_ينباوند_جمّع_سيسيون_ديكريبت": "olm.group_session.InboundGroupSession.decrypt",
    "ولم_جمّع_سيسيون_ينباوند_جمّع_سيسيون_فروم_بيكل": "olm.group_session.InboundGroupSession.from_pickle",
    "ولم_جمّع_سيسيون_ينباوند_جمّع_سيسيون_يكسبورت_سيسيون": "olm.group_session.InboundGroupSession.export_session",
    "ولم_جمّع_سيسيون_ينباوند_جمّع_سيسيون_يمبورت_سيسيون": "olm.group_session.InboundGroupSession.import_session",
    "ولم_ساس_ساس": "olm.sas.Sas",
    "ولم_ساس_ساس_جينيرات_بايتات": "olm.sas.Sas.generate_bytes",
    "ولم_ساس_ساس_ضبط_ثير_بوبكي": "olm.sas.Sas.set_their_pubkey",
    "ولم_ساس_ساس_كالكولات_ماك": "olm.sas.Sas.calculate_mac",
    "ولم_ساس_ساس_كالكولات_ماك_ثابت_أساس_64": "olm.sas.Sas.calculate_mac_fixed_base64",
    "ولم_ساس_ساس_كالكولات_ماك_لونج_كدف": "olm.sas.Sas.calculate_mac_long_kdf",
    "ولم_ساس_ولم_ساس_خطأ": "olm.sas.OlmSasError",
    "ولم_سيسيون_اوتباوند_سيسيون": "olm.session.OutboundSession",
    "ولم_سيسيون_سيسيون": "olm.session.Session",
    "ولم_سيسيون_سيسيون_بيكل": "olm.session.Session.pickle",
    "ولم_سيسيون_سيسيون_ديسكريب": "olm.session.Session.describe",
    "ولم_سيسيون_سيسيون_ديكريبت": "olm.session.Session.decrypt",
    "ولم_سيسيون_سيسيون_فروم_بيكل": "olm.session.Session.from_pickle",
    "ولم_سيسيون_سيسيون_مطابقات": "olm.session.Session.matches",
    "ولم_سيسيون_سيسيون_ينكريبت": "olm.session.Session.encrypt",
    "ولم_سيسيون_ولم_بر_مفتاح_ميساج": "olm.session.OlmPreKeyMessage",
    "ولم_سيسيون_ولم_سيسيون_خطأ": "olm.session.OlmSessionError",
    "ولم_سيسيون_ولم_ميساج": "olm.session.OlmMessage",
    "ولم_سيسيون_ينباوند_سيسيون": "olm.session.InboundSession",
    "ولم_وتيليتي_شا_256": "olm.utility.sha256",
    "ولم_وتيليتي_ولم_فيريفي_خطأ": "olm.utility.OlmVerifyError",
    "ولم_وتيليتي_ولم_هاش_خطأ": "olm.utility.OlmHashError",
    "ولم_وتيليتي_يد_25519_فيريفي": "olm.utility.ed25519_verify",
}

PYTHON_OLM_CONSTS = {
}

IMPORT_MODULES = ['olm', 'olm.account', 'olm.group_session', 'olm.pk', 'olm.sas', 'olm.session', 'olm.utility']
IMPORT_CHECK = r"(?<![\w.])(?:olm)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHON_OLM_HELP = [
    "# python_olm - مكتبة olm للغة APL",
]

_PYTHON_OLM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _python_olm_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTHON_OLM_CONSTS:
        return PYTHON_OLM_CONSTS[word]
    if word in PYTHON_OLM_FUNCS:
        return PYTHON_OLM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTHON_OLM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTHON_OLM_TOKEN.sub(_python_olm_replace, text)
