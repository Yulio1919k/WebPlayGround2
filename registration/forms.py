from django.contrib.auth.forms import (
    UserCreationForm,
    AuthenticationForm,
    PasswordResetForm,
    SetPasswordForm,
    PasswordChangeForm,
)
from django.contrib.auth.models import User
from django import forms
from .models import Profile


def _apply_placeholders(fields, placeholders, extra_class=""):
    for name, field in fields.items():
        css_class = "auth-input " + extra_class if extra_class else "auth-input"
        field.widget.attrs.update({
            "class": css_class,
            "placeholder": placeholders.get(name, field.label),
        })

class CustomUserCreationForm(UserCreationForm):

    first_name = forms.CharField(
        max_length=150,
        required=True,
        label="Nombre"
    )

    last_name = forms.CharField(
        max_length=150,
        required=True,
        label="Apellido"
    )

    email = forms.EmailField(
        required=True,
        label="Correo electrónico"
    )

    class Meta:
        model = User
        fields = (
            "first_name",
            "last_name",
            "username",
            "email",
        )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        _apply_placeholders(self.fields, {
            "first_name": "Nombre",
            "last_name": "Apellido",
            "username": "Usuario",
            "email": "Correo electrónico",
            "password1": "Contraseña",
            "password2": "Confirmar contraseña",
        })

    def clean_email(self):
        email = self.cleaned_data.get("email")
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError(
                "Este correo electrónico ya está registrado."
            )
        return email

    def save(self, commit=True):
        user = super().save(commit=False)

        user.first_name = self.cleaned_data["first_name"]
        user.last_name = self.cleaned_data["last_name"]
        user.email = self.cleaned_data["email"]

        if commit:
            user.save()

        return user

class LoginForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _apply_placeholders(self.fields, {
            "username": "Usuario",
            "password": "Contraseña",
        })

class CustomPasswordResetForm(PasswordResetForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _apply_placeholders(self.fields, {"email": "Correo electrónico"})


class CustomSetPasswordForm(SetPasswordForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _apply_placeholders(self.fields, {
            "new_password1": "Nueva contraseña",
            "new_password2": "Confirmar nueva contraseña",
        })


class CustomPasswordChangeForm(PasswordChangeForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _apply_placeholders(self.fields, {
            "old_password": "Contraseña actual",
            "new_password1": "Nueva contraseña",
            "new_password2": "Confirmar nueva contraseña",
        })
class ProfileUpdateForm(forms.ModelForm):
    email = forms.EmailField(required=True, label="Correo electrónico")

    class Meta:
        model = Profile
        fields = ("avatar", "bio")
        widgets = {"avatar": forms.FileInput}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance and self.instance.user_id:
            self.fields["email"].initial = self.instance.user.email
        self.fields["email"].widget.attrs.update({
            "class": "auth-input",
            "placeholder": "Correo electrónico",
        })
        self.fields["bio"].widget.attrs.update({
            "class": "auth-input auth-textarea",
            "placeholder": "Cuéntanos algo sobre ti",
            "rows": 3,
        })
        self.fields["avatar"].widget.attrs.update({
            "class": "avatar-input",
            "accept": "image/*",
        })

    def clean_email(self):
        email = self.cleaned_data.get("email")
        qs = User.objects.filter(email=email)
        if self.instance and self.instance.user_id:
            qs = qs.exclude(pk=self.instance.user_id)
        if qs.exists():
            raise forms.ValidationError(
                "Este correo electrónico ya está en uso por otro usuario."
            )
        return email

    def save(self, commit=True):
        profile = super().save(commit=False)
        profile.user.email = self.cleaned_data["email"]
        if commit:
            profile.user.save(update_fields=["email"])
            profile.save()
        return profile
