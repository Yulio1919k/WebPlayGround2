from django import forms

from .models import Profile


class ProfileForm(forms.ModelForm):
    MAX_AVATAR_MB = 2

    class Meta:
        model = Profile
        fields = ['avatar', 'bio', 'link']
        widgets = {
            'avatar': forms.ClearableFileInput(attrs={'class': 'form-control-file'}),
            'bio': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Cuéntanos algo sobre ti'}),
            'link': forms.URLInput(attrs={'class': 'form-control', 'placeholder': 'https://...'}),
        }

    def clean_avatar(self):
        avatar = self.cleaned_data.get('avatar')
        # Un archivo recién subido tiene content_type; el ya guardado no.
        if avatar and hasattr(avatar, 'content_type'):
            if avatar.size > self.MAX_AVATAR_MB * 1024 * 1024:
                raise forms.ValidationError(f"El avatar no puede pesar más de {self.MAX_AVATAR_MB} MB.")
        return avatar
