from django.conf import settings
from django.contrib.auth.tokens import default_token_generator
from django.core.mail import send_mail
from django.template.loader import render_to_string
from django.urls import reverse
from django.utils.encoding import force_bytes
from django.utils.http import urlsafe_base64_encode


def send_activation_email(request, user):
    """Envía al usuario un enlace de un solo uso para activar su cuenta."""
    path = reverse('activate', kwargs={
        'uidb64': urlsafe_base64_encode(force_bytes(user.pk)),
        'token': default_token_generator.make_token(user),
    })
    body = render_to_string('registration/activation_email.txt', {
        'user': user,
        'activation_url': request.build_absolute_uri(path),
        'hours': settings.PASSWORD_RESET_TIMEOUT // 3600,
    })
    send_mail("Activa tu cuenta", body, settings.DEFAULT_FROM_EMAIL, [user.email])
