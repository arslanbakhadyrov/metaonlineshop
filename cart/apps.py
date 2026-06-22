from django.apps import AppConfig


class CartConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'cart'
#AppConfig — это стандартный класс Django для настройки приложения, а CartConfig наследуется от него, чтобы Django понял, как подключать приложение cart