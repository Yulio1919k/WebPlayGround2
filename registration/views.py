from django.contrib import messages
from django.shortcuts import redirect
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import CreateView, UpdateView
from django.urls import reverse_lazy
from .forms import CustomUserCreationForm, ProfileUpdateForm, AvatarUpdateForm
from .models import Profile


class SignUpView(CreateView):
    form_class = CustomUserCreationForm
    success_url = reverse_lazy('login')
    template_name = 'registration/signup.html'

class ProfileUpdateView(LoginRequiredMixin, UpdateView):
    model = Profile
    form_class = ProfileUpdateForm
    template_name = 'registration/profile.html'
    success_url = reverse_lazy('profile')

    def get_object(self, queryset=None):
        profile, _created = Profile.objects.get_or_create(user=self.request.user)
        return profile

    def form_valid(self, form):
        messages.success(self.request, "Tu perfil se actualizó correctamente.")
        return super().form_valid(form)


class AvatarUpdateView(LoginRequiredMixin, View):
    """Recibe la foto desde el lápiz del perfil y la guarda."""
    http_method_names = ['post']

    def post(self, request, *args, **kwargs):
        profile, _created = Profile.objects.get_or_create(user=request.user)
        form = AvatarUpdateForm(request.POST, request.FILES, instance=profile)
        if request.FILES.get('avatar') and form.is_valid():
            form.save()
            messages.success(request, "Tu foto de perfil se actualizó.")
        else:
            messages.error(request, "No se pudo actualizar la foto. Elige una imagen válida.")
        return redirect('profile')
