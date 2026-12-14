from django.urls import path
from django.contrib.auth import views as auth_views
from .views import SignUpView, ProfileUpdateView, AvatarUpdateView
from .forms import (
    LoginForm,
    CustomPasswordResetForm,
    CustomSetPasswordForm,
    CustomPasswordChangeForm,
)
urlpatterns = [
    # Rutas propias
    path('signup/', SignUpView.as_view(), name='signup'),
    path('profile/', ProfileUpdateView.as_view(), name='profile'),
    path('profile/avatar/', AvatarUpdateView.as_view(), name='profile_avatar'),

      path('login/', auth_views.LoginView.as_view(form_class=LoginForm), name='login'),
    path(
        'password_change/',
        auth_views.PasswordChangeView.as_view(form_class=CustomPasswordChangeForm),
        name='password_change',
    ),
    path(
        'password_reset/',
        auth_views.PasswordResetView.as_view(
            form_class=CustomPasswordResetForm,
            email_template_name='registration/password_reset_email.txt',
        ),
        name='password_reset',
    ),
    path(
        'reset/<uidb64>/<token>/',
        auth_views.PasswordResetConfirmView.as_view(form_class=CustomSetPasswordForm),
        name='password_reset_confirm',
    ),
]