from django.urls import path

from .views import ProfileDetailView, ProfileListView, ProfileUpdateView

profiles_patterns = ([
    path('', ProfileListView.as_view(), name='list'),
    path('edit/', ProfileUpdateView.as_view(), name='edit'),
    path('<str:username>/', ProfileDetailView.as_view(), name='detail'),
], 'profiles')
