from django.urls import path
from . import views

urlpatterns = [
    path('', views.detect_mood, name='detect_mood'),
    path('spotify/login/', views.spotify_login, name='spotify_login'),
    path('spotify/callback/', views.spotify_callback, name='spotify_callback'),
]
