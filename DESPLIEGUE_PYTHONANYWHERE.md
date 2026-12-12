# Despliegue en PythonAnywhere

Sustituye `TUUSUARIO` por tu nombre de usuario de PythonAnywhere.

## 0. Antes de empezar
- Este proyecto usa **Django 6.1**, que necesita **Python 3.12 o superior**. En PythonAnywhere
  elige **3.12 o 3.13**. Si en la pestaña *Account → System Image* tu cuenta no ofrece esas
  versiones, cambia de *system image* (pasos en la ayuda de PythonAnywhere: "Changing your system image").
- En **cuentas gratuitas** el correo solo puede salir por **Gmail** (SMTP). Otros proveedores
  requieren cuenta de pago o un servicio por HTTP (Mailgun, SendGrid…).

## 1. Subir el código
**Opción recomendada (Git):** sube el proyecto a GitHub y en una consola Bash de PythonAnywhere:
```bash
git clone https://github.com/TUREPO/WebPlayGround.git
```
**Opción rápida (zip):** pestaña *Files* → sube el zip **sin** `.venv/` ni `.idea/` → en Bash: `unzip WebPlayGround.zip`.

## 2. Entorno virtual e instalación
```bash
mkvirtualenv --python=python3.13 webplayground-env     # usa python3.12 si prefieres
cd ~/WebPlayGround
pip install -r requirements.txt
```

## 3. Archivo `.env` (secretos)
```bash
cd ~/WebPlayGround
cp .env.example .env
python -c "import secrets; print(secrets.token_urlsafe(50))"   # copia el resultado
nano .env
```
Rellena `DJANGO_SECRET_KEY`, `DJANGO_ALLOWED_HOSTS=TUUSUARIO.pythonanywhere.com` y, si quieres
correo real, `EMAIL_HOST_USER` / `EMAIL_HOST_PASSWORD` (contraseña de aplicación de Gmail,
requiere verificación en dos pasos). Deja `DJANGO_DEBUG=False`.

## 4. Base de datos y estáticos
```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py collectstatic --noinput
python manage.py check --deploy
```
`check --deploy` debe mostrar solo avisos sobre HSTS/SSL (se resuelven en el paso 6) y el aviso
de CKEditor 4. No subas tu `db.sqlite3` local salvo que quieras conservar tus usuarios de prueba.

## 5. Crear la web app (pestaña **Web**)
1. *Add a new web app* → **Manual configuration** (no la opción "Django") → misma versión de Python del paso 2.
2. **Virtualenv:** `/home/TUUSUARIO/.virtualenvs/webplayground-env`
3. **Source code / Working directory:** `/home/TUUSUARIO/WebPlayGround`
4. Abre el **archivo WSGI** (enlace en la sección *Code*), borra su contenido y pega:
```python
import os
import sys

path = '/home/TUUSUARIO/WebPlayGround'
if path not in sys.path:
    sys.path.insert(0, path)

os.environ['DJANGO_SETTINGS_MODULE'] = 'webplayground.settings'

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```
(Las variables secretas las lee `settings.py` desde `.env`, no hace falta ponerlas aquí.)

## 6. Archivos estáticos y media (sección **Static files** de la pestaña Web)
| URL | Directorio |
|---|---|
| `/static/` | `/home/TUUSUARIO/WebPlayGround/staticfiles` |
| `/media/`  | `/home/TUUSUARIO/WebPlayGround/media` |

Activa **Force HTTPS** y pulsa **Reload**. Tu sitio queda en `https://TUUSUARIO.pythonanywhere.com`.

## 7. Probar
- `/` carga con estilos · `/admin/` entra con tu superusuario.
- Regístrate con un correo real: debe llegar el correo de activación.
- Sube un avatar en tu perfil: debe verse (usa la carpeta `/media/`).

## Actualizar después de cambios
```bash
workon webplayground-env
cd ~/WebPlayGround
git pull
pip install -r requirements.txt
python manage.py migrate
python manage.py collectstatic --noinput
```
y **Reload** en la pestaña Web.

## Si algo falla
Mira siempre el **Error log** (enlace en la pestaña Web).
- `DisallowedHost` → falta tu dominio en `DJANGO_ALLOWED_HOSTS`.
- `Falta DJANGO_SECRET_KEY` → el `.env` no está en `~/WebPlayGround/` o no tiene esa línea.
- Página sin estilos / 404 en `/static/` → faltó `collectstatic` o el mapeo del paso 6.
- Avatares que no cargan → falta el mapeo `/media/`.
- Error 403 de CSRF al enviar formularios → revisa que entras por `https://` y que el dominio está en `DJANGO_ALLOWED_HOSTS`.
- El correo no sale → en cuenta gratuita solo funciona Gmail; revisa la contraseña de aplicación.
