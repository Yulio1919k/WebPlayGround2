import shutil
import tempfile
from io import BytesIO

from django.contrib.auth.models import User
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
from django.urls import reverse
from PIL import Image

from .models import Profile

TEMP_MEDIA = tempfile.mkdtemp()


def imagen(nombre='a.png', size=(10, 10)):
    buf = BytesIO()
    Image.new('RGB', size, 'red').save(buf, 'PNG')
    return SimpleUploadedFile(nombre, buf.getvalue(), content_type='image/png')


@override_settings(MEDIA_ROOT=TEMP_MEDIA)
class ProfileTests(TestCase):
    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(TEMP_MEDIA, ignore_errors=True)
        super().tearDownClass()

    def setUp(self):
        self.ana = User.objects.create_user('ana', password='pw12345!x')
        self.luis = User.objects.create_user('luis', password='pw12345!x')

    def test_perfil_se_crea_automaticamente_con_el_usuario(self):
        self.assertTrue(Profile.objects.filter(user=self.ana).exists())

    def test_detalle_y_listado_son_publicos(self):
        self.assertEqual(self.client.get(reverse('profiles:list')).status_code, 200)
        r = self.client.get(reverse('profiles:detail', args=['ana']))
        self.assertContains(r, '@ana')
        self.assertNotContains(r, 'Editar perfil')

    def test_perfil_inexistente_da_404(self):
        self.assertEqual(self.client.get(reverse('profiles:detail', args=['nadie'])).status_code, 404)

    def test_editar_exige_login(self):
        url = reverse('profiles:edit')
        self.assertRedirects(self.client.get(url), f"{reverse('login')}?next={url}")

    def test_usuario_edita_solo_su_propio_perfil(self):
        self.client.force_login(self.ana)
        r = self.client.post(reverse('profiles:edit'), {'bio': 'Hola', 'link': 'https://ejemplo.com'})
        self.assertRedirects(r, reverse('profiles:detail', args=['ana']))
        self.ana.profile.refresh_from_db()
        self.luis.profile.refresh_from_db()
        self.assertEqual(self.ana.profile.bio, 'Hola')
        self.assertEqual(self.luis.profile.bio, '')

    def test_enlace_de_edicion_solo_en_mi_perfil(self):
        self.client.force_login(self.ana)
        self.assertContains(self.client.get(reverse('profiles:detail', args=['ana'])), 'Editar perfil')
        self.assertNotContains(self.client.get(reverse('profiles:detail', args=['luis'])), 'Editar perfil')

    def test_subir_avatar_y_reemplazarlo_borra_el_anterior(self):
        self.client.force_login(self.ana)
        self.client.post(reverse('profiles:edit'), {'avatar': imagen('uno.png'), 'bio': '', 'link': ''})
        self.ana.profile.refresh_from_db()
        primero = self.ana.profile.avatar.path
        self.assertIn(f'profiles/{self.ana.pk}/', primero.replace('\\', '/'))
        self.client.post(reverse('profiles:edit'), {'avatar': imagen('dos.png'), 'bio': '', 'link': ''})
        self.ana.profile.refresh_from_db()
        import os
        self.assertFalse(os.path.exists(primero))
        self.assertTrue(os.path.exists(self.ana.profile.avatar.path))

    def test_avatar_que_no_es_imagen_se_rechaza(self):
        self.client.force_login(self.ana)
        falso = SimpleUploadedFile('x.png', b'no soy una imagen', content_type='image/png')
        r = self.client.post(reverse('profiles:edit'), {'avatar': falso, 'bio': '', 'link': ''})
        self.assertEqual(r.status_code, 200)
        self.assertFalse(r.context['form'].is_valid())

    def test_usuario_inactivo_no_aparece(self):
        self.luis.is_active = False
        self.luis.save()
        self.assertEqual(self.client.get(reverse('profiles:detail', args=['luis'])).status_code, 404)
        self.assertNotContains(self.client.get(reverse('profiles:list')), 'luis')
