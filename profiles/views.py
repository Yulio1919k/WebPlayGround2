from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.models import User
from django.shortcuts import get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import DetailView, ListView, UpdateView

from .forms import ProfileForm
from .models import Profile


class ProfileListView(ListView):
    model = Profile
    template_name = 'profiles/profile_list.html'
    context_object_name = 'profiles'
    paginate_by = 12

    def get_queryset(self):
        return Profile.objects.select_related('user').filter(user__is_active=True)


class ProfileDetailView(DetailView):
    model = Profile
    template_name = 'profiles/profile_detail.html'
    context_object_name = 'profile'

    def get_object(self, queryset=None):
        user = get_object_or_404(User, username=self.kwargs['username'], is_active=True)
        profile, _ = Profile.objects.get_or_create(user=user)
        return profile


class ProfileUpdateView(LoginRequiredMixin, UpdateView):
    """Cada usuario solo puede editar SU perfil: no hay pk en la URL."""
    form_class = ProfileForm
    template_name = 'profiles/profile_form.html'

    def get_object(self, queryset=None):
        profile, _ = Profile.objects.get_or_create(user=self.request.user)
        return profile

    def get_success_url(self):
        return reverse_lazy('profiles:detail', args=[self.request.user.username])

    def form_valid(self, form):
        messages.success(self.request, "Perfil actualizado correctamente.")
        return super().form_valid(form)
