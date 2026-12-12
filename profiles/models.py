from django.conf import settings
from django.db import models


def custom_upload_to(instance, filename):
    """Guarda el avatar como profiles/<id_usuario>/<archivo>; al subir uno nuevo borra el anterior."""
    old = Profile.objects.filter(pk=instance.pk).first()
    if old and old.avatar and old.avatar.name != instance.avatar.name:
        old.avatar.delete(save=False)
    return f'profiles/{instance.user_id}/{filename}'


class Profile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='profile'
    )
    avatar = models.ImageField(verbose_name="Avatar", upload_to=custom_upload_to, null=True, blank=True)
    bio = models.TextField(verbose_name="Biografía", max_length=500, blank=True)
    link = models.URLField(verbose_name="Enlace", max_length=200, blank=True)

    class Meta:
        verbose_name = "perfil"
        verbose_name_plural = "perfiles"
        ordering = ['user__username']

    def __str__(self):
        return f'Perfil de {self.user.get_username()}'
