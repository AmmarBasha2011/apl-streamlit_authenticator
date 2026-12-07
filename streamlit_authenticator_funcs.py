"""مولّد تلقائياً — مكتبة streamlit_authenticator لـ APL.

مكتبة streamlit_authenticator للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية streamlit_authenticator، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

STREAMLIT_AUTHENTICATOR_FUNCS = {
    "ستريمليت_اوثينتيكاتور_عروض_اوثينتيكاتيون_عرض_اوثينتيكات": "streamlit_authenticator.views.authentication_view.Authenticate",
    "ستريمليت_اوثينتيكاتور_عروض_اوثينتيكاتيون_عرض_اوثينتيكات_حدّث_وسير_ديتيلس": "streamlit_authenticator.views.authentication_view.Authenticate.update_user_details",
    "ستريمليت_اوثينتيكاتور_عروض_اوثينتيكاتيون_عرض_اوثينتيكات_ريجيستير_وسير": "streamlit_authenticator.views.authentication_view.Authenticate.register_user",
    "ستريمليت_اوثينتيكاتور_عروض_اوثينتيكاتيون_عرض_اوثينتيكات_ريسيت_باسورد": "streamlit_authenticator.views.authentication_view.Authenticate.reset_password",
    "ستريمليت_اوثينتيكاتور_عروض_اوثينتيكاتيون_عرض_اوثينتيكات_فورجوت_باسورد": "streamlit_authenticator.views.authentication_view.Authenticate.forgot_password",
    "ستريمليت_اوثينتيكاتور_عروض_اوثينتيكاتيون_عرض_اوثينتيكات_فورجوت_وسيرنام": "streamlit_authenticator.views.authentication_view.Authenticate.forgot_username",
    "ستريمليت_اوثينتيكاتور_عروض_اوثينتيكاتيون_عرض_اوثينتيكات_لوجاوت": "streamlit_authenticator.views.authentication_view.Authenticate.logout",
    "ستريمليت_اوثينتيكاتور_عروض_اوثينتيكاتيون_عرض_اوثينتيكات_لوجين": "streamlit_authenticator.views.authentication_view.Authenticate.login",
    "ستريمليت_اوثينتيكاتور_عروض_اوثينتيكاتيون_عرض_اوثينتيكات_يكسبيريمينتال_جويست_لوجين": "streamlit_authenticator.views.authentication_view.Authenticate.experimental_guest_login",
    "ستريمليت_اوثينتيكاتور_كونتروليرس_اوثينتيكاتيون_كونترولير_اوثينتيكاتيون_كونترولير": "streamlit_authenticator.controllers.authentication_controller.AuthenticationController",
    "ستريمليت_اوثينتيكاتور_كونتروليرس_اوثينتيكاتيون_كونترولير_اوثينتيكاتيون_كونترولير_تشيك_تو_عامل_اوث_كود": "streamlit_authenticator.controllers.authentication_controller.AuthenticationController.check_two_factor_auth_code",
    "ستريمليت_اوثينتيكاتور_كونتروليرس_اوثينتيكاتيون_كونترولير_اوثينتيكاتيون_كونترولير_جويست_لوجين": "streamlit_authenticator.controllers.authentication_controller.AuthenticationController.guest_login",
    "ستريمليت_اوثينتيكاتور_كونتروليرس_اوثينتيكاتيون_كونترولير_اوثينتيكاتيون_كونترولير_جينيرات_تو_عامل_اوث_كود": "streamlit_authenticator.controllers.authentication_controller.AuthenticationController.generate_two_factor_auth_code",
    "ستريمليت_اوثينتيكاتور_كونتروليرس_اوثينتيكاتيون_كونترولير_اوثينتيكاتيون_كونترولير_حدّث_وسير_ديتيلس": "streamlit_authenticator.controllers.authentication_controller.AuthenticationController.update_user_details",
    "ستريمليت_اوثينتيكاتور_كونتروليرس_اوثينتيكاتيون_كونترولير_اوثينتيكاتيون_كونترولير_ريجيستير_وسير": "streamlit_authenticator.controllers.authentication_controller.AuthenticationController.register_user",
    "ستريمليت_اوثينتيكاتور_كونتروليرس_اوثينتيكاتيون_كونترولير_اوثينتيكاتيون_كونترولير_ريسيت_باسورد": "streamlit_authenticator.controllers.authentication_controller.AuthenticationController.reset_password",
    "ستريمليت_اوثينتيكاتور_كونتروليرس_اوثينتيكاتيون_كونترولير_اوثينتيكاتيون_كونترولير_سيند_باسورد": "streamlit_authenticator.controllers.authentication_controller.AuthenticationController.send_password",
    "ستريمليت_اوثينتيكاتور_كونتروليرس_اوثينتيكاتيون_كونترولير_اوثينتيكاتيون_كونترولير_سيند_وسيرنام": "streamlit_authenticator.controllers.authentication_controller.AuthenticationController.send_username",
    "ستريمليت_اوثينتيكاتور_كونتروليرس_اوثينتيكاتيون_كونترولير_اوثينتيكاتيون_كونترولير_فورجوت_باسورد": "streamlit_authenticator.controllers.authentication_controller.AuthenticationController.forgot_password",
    "ستريمليت_اوثينتيكاتور_كونتروليرس_اوثينتيكاتيون_كونترولير_اوثينتيكاتيون_كونترولير_فورجوت_وسيرنام": "streamlit_authenticator.controllers.authentication_controller.AuthenticationController.forgot_username",
    "ستريمليت_اوثينتيكاتور_كونتروليرس_اوثينتيكاتيون_كونترولير_اوثينتيكاتيون_كونترولير_لوجاوت": "streamlit_authenticator.controllers.authentication_controller.AuthenticationController.logout",
    "ستريمليت_اوثينتيكاتور_كونتروليرس_اوثينتيكاتيون_كونترولير_اوثينتيكاتيون_كونترولير_لوجين": "streamlit_authenticator.controllers.authentication_controller.AuthenticationController.login",
    "ستريمليت_اوثينتيكاتور_كونتروليرس_كوكي_كونترولير_كوكي_كونترولير": "streamlit_authenticator.controllers.cookie_controller.CookieController",
    "ستريمليت_اوثينتيكاتور_كونتروليرس_كوكي_كونترولير_كوكي_كونترولير_احذف_كوكي": "streamlit_authenticator.controllers.cookie_controller.CookieController.delete_cookie",
    "ستريمليت_اوثينتيكاتور_كونتروليرس_كوكي_كونترولير_كوكي_كونترولير_جلب_كوكي": "streamlit_authenticator.controllers.cookie_controller.CookieController.get_cookie",
    "ستريمليت_اوثينتيكاتور_كونتروليرس_كوكي_كونترولير_كوكي_كونترولير_ضبط_كوكي": "streamlit_authenticator.controllers.cookie_controller.CookieController.set_cookie",
    "ستريمليت_اوثينتيكاتور_موديلس_اوثينتيكاتيون_موديل_اوثينتيكاتيون_موديل": "streamlit_authenticator.models.authentication_model.AuthenticationModel",
    "ستريمليت_اوثينتيكاتور_موديلس_اوثينتيكاتيون_موديل_اوثينتيكاتيون_موديل_تشيك_كريدينتيالس": "streamlit_authenticator.models.authentication_model.AuthenticationModel.check_credentials",
    "ستريمليت_اوثينتيكاتور_موديلس_اوثينتيكاتيون_موديل_اوثينتيكاتيون_موديل_جويست_لوجين": "streamlit_authenticator.models.authentication_model.AuthenticationModel.guest_login",
    "ستريمليت_اوثينتيكاتور_موديلس_اوثينتيكاتيون_موديل_اوثينتيكاتيون_موديل_جينيرات_تو_عامل_اوث_كود": "streamlit_authenticator.models.authentication_model.AuthenticationModel.generate_two_factor_auth_code",
    "ستريمليت_اوثينتيكاتور_موديلس_اوثينتيكاتيون_موديل_اوثينتيكاتيون_موديل_حدّث_وسير_ديتيلس": "streamlit_authenticator.models.authentication_model.AuthenticationModel.update_user_details",
    "ستريمليت_اوثينتيكاتور_موديلس_اوثينتيكاتيون_موديل_اوثينتيكاتيون_موديل_ريجيستير_وسير": "streamlit_authenticator.models.authentication_model.AuthenticationModel.register_user",
    "ستريمليت_اوثينتيكاتور_موديلس_اوثينتيكاتيون_موديل_اوثينتيكاتيون_موديل_ريسيت_باسورد": "streamlit_authenticator.models.authentication_model.AuthenticationModel.reset_password",
    "ستريمليت_اوثينتيكاتور_موديلس_اوثينتيكاتيون_موديل_اوثينتيكاتيون_موديل_سيند_باسورد": "streamlit_authenticator.models.authentication_model.AuthenticationModel.send_password",
    "ستريمليت_اوثينتيكاتور_موديلس_اوثينتيكاتيون_موديل_اوثينتيكاتيون_موديل_سيند_وسيرنام": "streamlit_authenticator.models.authentication_model.AuthenticationModel.send_username",
    "ستريمليت_اوثينتيكاتور_موديلس_اوثينتيكاتيون_موديل_اوثينتيكاتيون_موديل_سيند_يميل": "streamlit_authenticator.models.authentication_model.AuthenticationModel.send_email",
    "ستريمليت_اوثينتيكاتور_موديلس_اوثينتيكاتيون_موديل_اوثينتيكاتيون_موديل_فورجوت_باسورد": "streamlit_authenticator.models.authentication_model.AuthenticationModel.forgot_password",
    "ستريمليت_اوثينتيكاتور_موديلس_اوثينتيكاتيون_موديل_اوثينتيكاتيون_موديل_فورجوت_وسيرنام": "streamlit_authenticator.models.authentication_model.AuthenticationModel.forgot_username",
    "ستريمليت_اوثينتيكاتور_موديلس_اوثينتيكاتيون_موديل_اوثينتيكاتيون_موديل_لوجاوت": "streamlit_authenticator.models.authentication_model.AuthenticationModel.logout",
    "ستريمليت_اوثينتيكاتور_موديلس_اوثينتيكاتيون_موديل_اوثينتيكاتيون_موديل_لوجين": "streamlit_authenticator.models.authentication_model.AuthenticationModel.login",
    "ستريمليت_اوثينتيكاتور_موديلس_كلاود_كلاود_موديل_كلاود_موديل": "streamlit_authenticator.models.cloud.cloud_model.CloudModel",
    "ستريمليت_اوثينتيكاتور_موديلس_كلاود_كلاود_موديل_كلاود_موديل_جلب_ريموت_فاريابل": "streamlit_authenticator.models.cloud.cloud_model.CloudModel.get_remote_variable",
    "ستريمليت_اوثينتيكاتور_موديلس_كلاود_كلاود_موديل_كلاود_موديل_سيند_يميل": "streamlit_authenticator.models.cloud.cloud_model.CloudModel.send_email",
    "ستريمليت_اوثينتيكاتور_موديلس_كوكي_موديل_كوكي_موديل": "streamlit_authenticator.models.cookie_model.CookieModel",
    "ستريمليت_اوثينتيكاتور_موديلس_كوكي_موديل_كوكي_موديل_احذف_كوكي": "streamlit_authenticator.models.cookie_model.CookieModel.delete_cookie",
    "ستريمليت_اوثينتيكاتور_موديلس_كوكي_موديل_كوكي_موديل_جلب_كوكي": "streamlit_authenticator.models.cookie_model.CookieModel.get_cookie",
    "ستريمليت_اوثينتيكاتور_موديلس_كوكي_موديل_كوكي_موديل_ضبط_كوكي": "streamlit_authenticator.models.cookie_model.CookieModel.set_cookie",
    "ستريمليت_اوثينتيكاتور_موديلس_وث_2_جوجل_موديل_جوجل_موديل": "streamlit_authenticator.models.oauth2.google_model.GoogleModel",
    "ستريمليت_اوثينتيكاتور_موديلس_وث_2_جوجل_موديل_جوجل_موديل_جلب_جوجل_وسير_معلومات": "streamlit_authenticator.models.oauth2.google_model.GoogleModel.get_google_user_info",
    "ستريمليت_اوثينتيكاتور_موديلس_وث_2_جوجل_موديل_جوجل_موديل_جويست_لوجين": "streamlit_authenticator.models.oauth2.google_model.GoogleModel.guest_login",
    "ستريمليت_اوثينتيكاتور_موديلس_وث_2_جوجل_موديل_جوجل_موديل_جينيرات_كود_تشالينج": "streamlit_authenticator.models.oauth2.google_model.GoogleModel.generate_code_challenge",
    "ستريمليت_اوثينتيكاتور_موديلس_وث_2_جوجل_موديل_جوجل_موديل_جينيرات_كود_فيريفير": "streamlit_authenticator.models.oauth2.google_model.GoogleModel.generate_code_verifier",
    "ستريمليت_اوثينتيكاتور_موديلس_وث_2_جوجل_موديل_جوجل_موديل_لوجين_جوجل": "streamlit_authenticator.models.oauth2.google_model.GoogleModel.login_google",
    "ستريمليت_اوثينتيكاتور_موديلس_وث_2_ميكروسوفت_موديل_ميكروسوفت_موديل": "streamlit_authenticator.models.oauth2.microsoft_model.MicrosoftModel",
    "ستريمليت_اوثينتيكاتور_موديلس_وث_2_ميكروسوفت_موديل_ميكروسوفت_موديل_جلب_ميكروسوفت_وسير_معلومات": "streamlit_authenticator.models.oauth2.microsoft_model.MicrosoftModel.get_microsoft_user_info",
    "ستريمليت_اوثينتيكاتور_موديلس_وث_2_ميكروسوفت_موديل_ميكروسوفت_موديل_جويست_لوجين": "streamlit_authenticator.models.oauth2.microsoft_model.MicrosoftModel.guest_login",
    "ستريمليت_اوثينتيكاتور_موديلس_وث_2_ميكروسوفت_موديل_ميكروسوفت_موديل_جينيرات_كود_تشالينج": "streamlit_authenticator.models.oauth2.microsoft_model.MicrosoftModel.generate_code_challenge",
    "ستريمليت_اوثينتيكاتور_موديلس_وث_2_ميكروسوفت_موديل_ميكروسوفت_موديل_جينيرات_كود_فيريفير": "streamlit_authenticator.models.oauth2.microsoft_model.MicrosoftModel.generate_code_verifier",
    "ستريمليت_اوثينتيكاتور_موديلس_وث_2_ميكروسوفت_موديل_ميكروسوفت_موديل_ديكود_جوت": "streamlit_authenticator.models.oauth2.microsoft_model.MicrosoftModel.decode_jwt",
    "ستريمليت_اوثينتيكاتور_موديلس_وث_2_ميكروسوفت_موديل_ميكروسوفت_موديل_لوجين_ميكروسوفت": "streamlit_authenticator.models.oauth2.microsoft_model.MicrosoftModel.login_microsoft",
    "ستريمليت_اوثينتيكاتور_وتيليتيس_فاليداتور_فاليداتور": "streamlit_authenticator.utilities.validator.Validator",
    "ستريمليت_اوثينتيكاتور_وتيليتيس_فاليداتور_فاليداتور_دياجنوس_باسورد": "streamlit_authenticator.utilities.validator.Validator.diagnose_password",
    "ستريمليت_اوثينتيكاتور_وتيليتيس_فاليداتور_فاليداتور_فاليدات_اسم": "streamlit_authenticator.utilities.validator.Validator.validate_name",
    "ستريمليت_اوثينتيكاتور_وتيليتيس_فاليداتور_فاليداتور_فاليدات_باسورد": "streamlit_authenticator.utilities.validator.Validator.validate_password",
    "ستريمليت_اوثينتيكاتور_وتيليتيس_فاليداتور_فاليداتور_فاليدات_طول": "streamlit_authenticator.utilities.validator.Validator.validate_length",
    "ستريمليت_اوثينتيكاتور_وتيليتيس_فاليداتور_فاليداتور_فاليدات_وسيرنام": "streamlit_authenticator.utilities.validator.Validator.validate_username",
    "ستريمليت_اوثينتيكاتور_وتيليتيس_فاليداتور_فاليداتور_فاليدات_يميل": "streamlit_authenticator.utilities.validator.Validator.validate_email",
    "ستريمليت_اوثينتيكاتور_وتيليتيس_هاشير_هاشير": "streamlit_authenticator.utilities.hasher.Hasher",
    "ستريمليت_اوثينتيكاتور_وتيليتيس_هاشير_هاشير_تشيك_بو": "streamlit_authenticator.utilities.hasher.Hasher.check_pw",
    "ستريمليت_اوثينتيكاتور_وتيليتيس_هاشير_هاشير_هاش": "streamlit_authenticator.utilities.hasher.Hasher.hash",
    "ستريمليت_اوثينتيكاتور_وتيليتيس_هاشير_هاشير_هاش_باسوردس": "streamlit_authenticator.utilities.hasher.Hasher.hash_passwords",
    "ستريمليت_اوثينتيكاتور_وتيليتيس_هاشير_هاشير_هاش_قائمة": "streamlit_authenticator.utilities.hasher.Hasher.hash_list",
    "ستريمليت_اوثينتيكاتور_وتيليتيس_هاشير_هاشير_هل_هاش": "streamlit_authenticator.utilities.hasher.Hasher.is_hash",
    "ستريمليت_اوثينتيكاتور_وتيليتيس_هيلبيرس_هيلبيرس": "streamlit_authenticator.utilities.helpers.Helpers",
    "ستريمليت_اوثينتيكاتور_وتيليتيس_هيلبيرس_هيلبيرس_اقرأ_إعداد_ملف": "streamlit_authenticator.utilities.helpers.Helpers.read_config_file",
    "ستريمليت_اوثينتيكاتور_وتيليتيس_هيلبيرس_هيلبيرس_اكتب_إعداد_ملف": "streamlit_authenticator.utilities.helpers.Helpers.write_config_file",
    "ستريمليت_اوثينتيكاتور_وتيليتيس_هيلبيرس_هيلبيرس_تشيك_كابتشا": "streamlit_authenticator.utilities.helpers.Helpers.check_captcha",
    "ستريمليت_اوثينتيكاتور_وتيليتيس_هيلبيرس_هيلبيرس_جينيرات_عشوائي_نص": "streamlit_authenticator.utilities.helpers.Helpers.generate_random_string",
    "ستريمليت_اوثينتيكاتور_وتيليتيس_هيلبيرس_هيلبيرس_جينيرات_كابتشا": "streamlit_authenticator.utilities.helpers.Helpers.generate_captcha",
    "ستريمليت_اوثينتيكاتور_وتيليتيس_هيلبيرس_هيلبيرس_حدّث_إعداد_ملف": "streamlit_authenticator.utilities.helpers.Helpers.update_config_file",
    "ستريمليت_اوثينتيكاتور_وتيليتيس_يكسيبتيونس_اوثينتيكات_خطأ": "streamlit_authenticator.utilities.exceptions.AuthenticateError",
    "ستريمليت_اوثينتيكاتور_وتيليتيس_يكسيبتيونس_تو_عامل_اوث_خطأ": "streamlit_authenticator.utilities.exceptions.TwoFactorAuthError",
    "ستريمليت_اوثينتيكاتور_وتيليتيس_يكسيبتيونس_حدّث_خطأ": "streamlit_authenticator.utilities.exceptions.UpdateError",
    "ستريمليت_اوثينتيكاتور_وتيليتيس_يكسيبتيونس_ديبريكاتيون_خطأ": "streamlit_authenticator.utilities.exceptions.DeprecationError",
    "ستريمليت_اوثينتيكاتور_وتيليتيس_يكسيبتيونس_ريجيستير_خطأ": "streamlit_authenticator.utilities.exceptions.RegisterError",
    "ستريمليت_اوثينتيكاتور_وتيليتيس_يكسيبتيونس_ريسيت_خطأ": "streamlit_authenticator.utilities.exceptions.ResetError",
    "ستريمليت_اوثينتيكاتور_وتيليتيس_يكسيبتيونس_فورجوت_خطأ": "streamlit_authenticator.utilities.exceptions.ForgotError",
    "ستريمليت_اوثينتيكاتور_وتيليتيس_يكسيبتيونس_كريدينتيالس_خطأ": "streamlit_authenticator.utilities.exceptions.CredentialsError",
    "ستريمليت_اوثينتيكاتور_وتيليتيس_يكسيبتيونس_كلاود_خطأ": "streamlit_authenticator.utilities.exceptions.CloudError",
    "ستريمليت_اوثينتيكاتور_وتيليتيس_يكسيبتيونس_لوجاوت_خطأ": "streamlit_authenticator.utilities.exceptions.LogoutError",
    "ستريمليت_اوثينتيكاتور_وتيليتيس_يكسيبتيونس_لوجين_خطأ": "streamlit_authenticator.utilities.exceptions.LoginError",
    "ستريمليت_اوثينتيكاتور_وتيليتيس_ينكريبتور_ينكريبتور": "streamlit_authenticator.utilities.encryptor.Encryptor",
    "ستريمليت_اوثينتيكاتور_وتيليتيس_ينكريبتور_ينكريبتور_ديكريبت": "streamlit_authenticator.utilities.encryptor.Encryptor.decrypt",
    "ستريمليت_اوثينتيكاتور_وتيليتيس_ينكريبتور_ينكريبتور_ينكريبت": "streamlit_authenticator.utilities.encryptor.Encryptor.encrypt",
}

STREAMLIT_AUTHENTICATOR_CONSTS = {
    "ستريمليت_اوثينتيكاتور_بارامس_AUTO_HASH_MAX_USERS": "streamlit_authenticator.params.AUTO_HASH_MAX_USERS",
    "ستريمليت_اوثينتيكاتور_بارامس_AUTO_HASH_MAX_USERS_LINK": "streamlit_authenticator.params.AUTO_HASH_MAX_USERS_LINK",
    "ستريمليت_اوثينتيكاتور_بارامس_PRE_GUEST_LOGIN_SLEEP_TIME": "streamlit_authenticator.params.PRE_GUEST_LOGIN_SLEEP_TIME",
    "ستريمليت_اوثينتيكاتور_بارامس_PRE_LOGIN_SLEEP_TIME": "streamlit_authenticator.params.PRE_LOGIN_SLEEP_TIME",
    "ستريمليت_اوثينتيكاتور_بارامس_SEND_EMAIL": "streamlit_authenticator.params.SEND_EMAIL",
    "ستريمليت_اوثينتيكاتور_بارامس_TWO_عامل_AUTH_LINK": "streamlit_authenticator.params.TWO_FACTOR_AUTH_LINK",
    "ستريمليت_اوثينتيكاتور_بارامس_باسورد_ينستروكتيونس": "streamlit_authenticator.params.PASSWORD_INSTRUCTIONS",
    "ستريمليت_اوثينتيكاتور_بارامس_ريجيستير_USER_LINK": "streamlit_authenticator.params.REGISTER_USER_LINK",
    "ستريمليت_اوثينتيكاتور_بارامس_ريموت_فاريابليس_LINK": "streamlit_authenticator.params.REMOTE_VARIABLES_LINK",
    "ستريمليت_اوثينتيكاتور_بارامس_سيرفير_URL": "streamlit_authenticator.params.SERVER_URL",
    "ستريمليت_اوثينتيكاتور_بارامس_مهلة": "streamlit_authenticator.params.TIMEOUT",
}

IMPORT_MODULES = ['streamlit_authenticator', 'streamlit_authenticator.controllers.authentication_controller', 'streamlit_authenticator.controllers.cookie_controller', 'streamlit_authenticator.models.authentication_model', 'streamlit_authenticator.models.cloud.cloud_model', 'streamlit_authenticator.models.cookie_model', 'streamlit_authenticator.models.oauth2.google_model', 'streamlit_authenticator.models.oauth2.microsoft_model', 'streamlit_authenticator.params', 'streamlit_authenticator.utilities.encryptor', 'streamlit_authenticator.utilities.exceptions', 'streamlit_authenticator.utilities.hasher', 'streamlit_authenticator.utilities.helpers', 'streamlit_authenticator.utilities.validator', 'streamlit_authenticator.views.authentication_view']
IMPORT_CHECK = r"(?<![\w.])(?:streamlit_authenticator)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

STREAMLIT_AUTHENTICATOR_HELP = [
    "# streamlit_authenticator - مكتبة streamlit_authenticator للغة APL",
]

_STREAMLIT_AUTHENTICATOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _streamlit_authenticator_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in STREAMLIT_AUTHENTICATOR_CONSTS:
        return STREAMLIT_AUTHENTICATOR_CONSTS[word]
    if word in STREAMLIT_AUTHENTICATOR_FUNCS:
        return STREAMLIT_AUTHENTICATOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def STREAMLIT_AUTHENTICATOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _STREAMLIT_AUTHENTICATOR_TOKEN.sub(_streamlit_authenticator_replace, text)
