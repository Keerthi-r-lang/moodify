from pathlib import Path
import os

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent


# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = 'django-insecure-ibkaov1hqh%-e*b1u-e&ouop5!a#%+48n@&ndbngxtw-xjlao5'

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True

ALLOWED_HOSTS = [
    '127.0.0.1',
    'localhost',
    '.trycloudflare.com',
    '192.168.29.136',   # <-- YOUR WIFI IP
    '192.168.29.0/24',  # <-- allows entire local network
    '*',                # <-- optional: allows all hosts (safe in local dev)
]


CSRF_TRUSTED_ORIGINS = [
    'https://*.trycloudflare.com',
    'https://localhost',
    'https://127.0.0.1',
]

# Application definition

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'sslserver',

    # your app
    'core',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'moodify.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',

        # Templates folder for HTML
        'DIRS': [os.path.join(BASE_DIR, 'core/templates')],

        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'moodify.wsgi.application'

# Database
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# Password validation
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

# Internationalization
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True

# Static files
STATIC_URL = '/static/'
STATICFILES_DIRS = [os.path.join(BASE_DIR, 'core/static')]

# Default primary key field type
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'


# ---------------------------------------------------
#  SPOTIFY API CONFIGURATION (FINAL + CORRECT)
# ---------------------------------------------------

# Your real Spotify credentials
SPOTIFY_CLIENT_ID = "bfd583d80efb4c06b5780a7ab8e878bf"
SPOTIFY_CLIENT_SECRET = "8b88e4c5e27c4ce8a85f6b6e781bca7e"

# Must match exactly what you added in Spotify Developer Dashboard
SPOTIFY_REDIRECT_URI = "http://127.0.0.1:8000/spotify/callback/"

# Mood → Playlist mapping
EMOTION_PLAYLISTS = {
    "angry": "https://open.spotify.com/playlist/3JJI5oCuTcjJAU0fEWhkdP",
    "sad": "https://open.spotify.com/playlist/6BeIaEjvEbt9AO7KOV1Mvr",
    "happy": "https://open.spotify.com/playlist/2FB07YHZQYIDGww4d3yv1i",
    "fearful": "https://open.spotify.com/playlist/5PM1GfMKAhYTCCHEPNpkUo",
    "disgusted": "https://open.spotify.com/playlist/6vQbkUBhgLRJ2hgBAlj6dy",
    "surprised": "https://open.spotify.com/playlist/1IUFlzska4FgfXtmd7aRsw",
    "neutral": "https://open.spotify.com/playlist/04CmNqOKYQSRjgnrzOJkFC",
}
