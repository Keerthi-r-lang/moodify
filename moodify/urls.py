from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect

urlpatterns = [
    path('admin/', admin.site.urls),

    # Redirect root → detect view
    path('', lambda request: redirect('/detect/')),

    # Core app routes
    path('detect/', include('core.urls')),
    path('spotify/', include('spotify_auth.urls')),
]
