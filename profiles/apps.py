from django.apps import AppConfig


class ProfilesConfig(AppConfig):
    name = 'profiles'
    verbose_name = "Perfiles"

    def ready(self):
        from . import signals  # noqa: F401
