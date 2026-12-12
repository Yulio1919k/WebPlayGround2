from django.conf import settings
from django.db import migrations


def crear_perfiles(apps, schema_editor):
    """Los usuarios creados antes de esta app no tienen perfil: se les crea uno vacío."""
    User = apps.get_model(*settings.AUTH_USER_MODEL.split('.'))
    Profile = apps.get_model('profiles', 'Profile')
    existentes = set(Profile.objects.values_list('user_id', flat=True))
    Profile.objects.bulk_create(
        [Profile(user_id=u) for u in User.objects.exclude(pk__in=existentes).values_list('pk', flat=True)]
    )


class Migration(migrations.Migration):
    dependencies = [('profiles', '0001_initial')]
    operations = [migrations.RunPython(crear_perfiles, migrations.RunPython.noop)]
