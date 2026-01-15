import random

class URLs:
    URL_site = 'https://stellarburgers.education-services.ru'

    URL_login = 'https://stellarburgers.education-services.ru/login'

    URL_base_url = 'https://stellarburgers.education-services.ru/api'

class EndUrls:
    End_url_delete = '/auth/user'

    End_url_register = '/auth/register'

    End_url_forgot_password = '/forgot-password'


class UserData:
    email = f"Diplom{random.randint(10000, 99999)}@yandex.ru"
    password = "Diplom3Password"
    name = "Diplom3Login"
