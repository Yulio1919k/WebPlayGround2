from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin


class ValidatePermisoRequeridoMixin(LoginRequiredMixin):

    login_url = "login"
    redirect_field_name = "next"

    def handle_no_permission(self):
        messages.warning(
            self.request,
            "Debes iniciar sesión para poder continuar."
        )
        return super().handle_no_permission()