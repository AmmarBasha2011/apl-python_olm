Last updated: 2026-12-04

# مكتبة python_olm للغة APL

مكتبة olm للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `olm`.

## التثبيت

```
عمار مكتبة تحميل python_olm
```

أو من داخل مشروعك:

```apl
استورد olm
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `olm`، فلازم تكون متسطبة:

```
pip install python-olm
```

## الكلمات اللي بتضيفها

**57 عنصراً عربياً** (الدوال: 57، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ولم_اكاونت_اكاونت` | `olm.account.Account` | دالة |
| `ولم_اكاونت_اكاونت_احذف_واحد_وقت_مفاتيح` | `olm.account.Account.remove_one_time_keys` | دالة |
| `ولم_اكاونت_اكاونت_بيكل` | `olm.account.Account.pickle` | دالة |
| `ولم_اكاونت_اكاونت_جينيرات_فالباك_مفتاح` | `olm.account.Account.generate_fallback_key` | دالة |
| `ولم_اكاونت_اكاونت_جينيرات_واحد_وقت_مفاتيح` | `olm.account.Account.generate_one_time_keys` | دالة |
| `ولم_اكاونت_اكاونت_سيجن` | `olm.account.Account.sign` | دالة |
| `ولم_اكاونت_اكاونت_فروم_بيكل` | `olm.account.Account.from_pickle` | دالة |
| `ولم_اكاونت_اكاونت_فورجيت_ولد_فالباك_مفتاح` | `olm.account.Account.forget_old_fallback_key` | دالة |
| `ولم_اكاونت_اكاونت_مارك_مفاتيح_اس_بوبليشيد` | `olm.account.Account.mark_keys_as_published` | دالة |
| `ولم_اكاونت_ولم_اكاونت_خطأ` | `olm.account.OlmAccountError` | دالة |
| `ولم_بك_بك_ديكريبتيون` | `olm.pk.PkDecryption` | دالة |
| `ولم_بك_بك_ديكريبتيون_بيكل` | `olm.pk.PkDecryption.pickle` | دالة |
| `ولم_بك_بك_ديكريبتيون_خطأ` | `olm.pk.PkDecryptionError` | دالة |
| `ولم_بك_بك_ديكريبتيون_ديكريبت` | `olm.pk.PkDecryption.decrypt` | دالة |
| `ولم_بك_بك_ديكريبتيون_فروم_بيكل` | `olm.pk.PkDecryption.from_pickle` | دالة |
| `ولم_بك_بك_سيجنينج` | `olm.pk.PkSigning` | دالة |
| `ولم_بك_بك_سيجنينج_جينيرات_سيد` | `olm.pk.PkSigning.generate_seed` | دالة |
| `ولم_بك_بك_سيجنينج_خطأ` | `olm.pk.PkSigningError` | دالة |
| `ولم_بك_بك_سيجنينج_سيجن` | `olm.pk.PkSigning.sign` | دالة |
| `ولم_بك_بك_ميساج` | `olm.pk.PkMessage` | دالة |
| `ولم_بك_بك_ينكريبتيون` | `olm.pk.PkEncryption` | دالة |
| `ولم_بك_بك_ينكريبتيون_خطأ` | `olm.pk.PkEncryptionError` | دالة |
| `ولم_بك_بك_ينكريبتيون_ينكريبت` | `olm.pk.PkEncryption.encrypt` | دالة |
| `ولم_جمّع_سيسيون_اوتباوند_جمّع_سيسيون` | `olm.group_session.OutboundGroupSession` | دالة |
| `ولم_جمّع_سيسيون_اوتباوند_جمّع_سيسيون_بيكل` | `olm.group_session.OutboundGroupSession.pickle` | دالة |
| `ولم_جمّع_سيسيون_اوتباوند_جمّع_سيسيون_فروم_بيكل` | `olm.group_session.OutboundGroupSession.from_pickle` | دالة |
| `ولم_جمّع_سيسيون_اوتباوند_جمّع_سيسيون_ينكريبت` | `olm.group_session.OutboundGroupSession.encrypt` | دالة |
| `ولم_جمّع_سيسيون_ولم_جمّع_سيسيون_خطأ` | `olm.group_session.OlmGroupSessionError` | دالة |
| `ولم_جمّع_سيسيون_ينباوند_جمّع_سيسيون` | `olm.group_session.InboundGroupSession` | دالة |
| `ولم_جمّع_سيسيون_ينباوند_جمّع_سيسيون_بيكل` | `olm.group_session.InboundGroupSession.pickle` | دالة |
| `ولم_جمّع_سيسيون_ينباوند_جمّع_سيسيون_ديكريبت` | `olm.group_session.InboundGroupSession.decrypt` | دالة |
| `ولم_جمّع_سيسيون_ينباوند_جمّع_سيسيون_فروم_بيكل` | `olm.group_session.InboundGroupSession.from_pickle` | دالة |
| `ولم_جمّع_سيسيون_ينباوند_جمّع_سيسيون_يكسبورت_سيسيون` | `olm.group_session.InboundGroupSession.export_session` | دالة |
| `ولم_جمّع_سيسيون_ينباوند_جمّع_سيسيون_يمبورت_سيسيون` | `olm.group_session.InboundGroupSession.import_session` | دالة |
| `ولم_ساس_ساس` | `olm.sas.Sas` | دالة |
| `ولم_ساس_ساس_جينيرات_بايتات` | `olm.sas.Sas.generate_bytes` | دالة |
| `ولم_ساس_ساس_ضبط_ثير_بوبكي` | `olm.sas.Sas.set_their_pubkey` | دالة |
| `ولم_ساس_ساس_كالكولات_ماك` | `olm.sas.Sas.calculate_mac` | دالة |
| `ولم_ساس_ساس_كالكولات_ماك_ثابت_أساس_64` | `olm.sas.Sas.calculate_mac_fixed_base64` | دالة |
| `ولم_ساس_ساس_كالكولات_ماك_لونج_كدف` | `olm.sas.Sas.calculate_mac_long_kdf` | دالة |
| `ولم_ساس_ولم_ساس_خطأ` | `olm.sas.OlmSasError` | دالة |
| `ولم_سيسيون_اوتباوند_سيسيون` | `olm.session.OutboundSession` | دالة |
| `ولم_سيسيون_سيسيون` | `olm.session.Session` | دالة |
| `ولم_سيسيون_سيسيون_بيكل` | `olm.session.Session.pickle` | دالة |
| `ولم_سيسيون_سيسيون_ديسكريب` | `olm.session.Session.describe` | دالة |
| `ولم_سيسيون_سيسيون_ديكريبت` | `olm.session.Session.decrypt` | دالة |
| `ولم_سيسيون_سيسيون_فروم_بيكل` | `olm.session.Session.from_pickle` | دالة |
| `ولم_سيسيون_سيسيون_مطابقات` | `olm.session.Session.matches` | دالة |
| `ولم_سيسيون_سيسيون_ينكريبت` | `olm.session.Session.encrypt` | دالة |
| `ولم_سيسيون_ولم_بر_مفتاح_ميساج` | `olm.session.OlmPreKeyMessage` | دالة |
| `ولم_سيسيون_ولم_سيسيون_خطأ` | `olm.session.OlmSessionError` | دالة |
| `ولم_سيسيون_ولم_ميساج` | `olm.session.OlmMessage` | دالة |
| `ولم_سيسيون_ينباوند_سيسيون` | `olm.session.InboundSession` | دالة |
| `ولم_وتيليتي_شا_256` | `olm.utility.sha256` | دالة |
| `ولم_وتيليتي_ولم_فيريفي_خطأ` | `olm.utility.OlmVerifyError` | دالة |
| `ولم_وتيليتي_ولم_هاش_خطأ` | `olm.utility.OlmHashError` | دالة |
| `ولم_وتيليتي_يد_25519_فيريفي` | `olm.utility.ed25519_verify` | دالة |
