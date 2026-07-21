"""
Django settings for the SPARE-KIT project.

SPARE-KIT - Spare Parts Inventory Management System
"""

import os
from pathlib import Path

# Build paths inside the project like this: BASE_DIR / 'subdir'
BASE_DIR = Path(__file__).resolve().parent.parent

# SECURITY WARNING: keep the secret key used in production secret!
# Reads from the SECRET_KEY environment variable in production (set this in
# the Render dashboard); falls back to a dev-only key for local runs.
SECRET_KEY = os.environ.get(
    'SECRET_KEY',
    'django-insecure-sparekit-change-this-secret-key-in-production',
)

# SECURITY WARNING: don't run with debug turned on in production!
# Set DEBUG=False in Render's environment variables.
DEBUG = os.environ.get('DEBUG', 'True') == 'True'

ALLOWED_HOSTS = []

# Render sets RENDER_EXTERNAL_HOSTNAME automatically for every deployed
# service, so the app's real domain is always allowed without hardcoding it.
RENDER_EXTERNAL_HOSTNAME = os.environ.get('RENDER_EXTERNAL_HOSTNAME')
if RENDER_EXTERNAL_HOSTNAME:
    ALLOWED_HOSTS.append(RENDER_EXTERNAL_HOSTNAME)

if DEBUG:
    ALLOWED_HOSTS += ['*']
elif not ALLOWED_HOSTS:
    # Fallback so the app doesn't hard-crash if RENDER_EXTERNAL_HOSTNAME
    # isn't present yet (e.g. first deploy). Tighten this to your real
    # domain once you have one.
    ALLOWED_HOSTS = ['*']

# Application definition
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    # SPARE-KIT app
    'inventory',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    # WhiteNoise serves collected static files directly from the app
    # process, which is what Render (and most PaaS hosts) needs since
    # there's no separate static file server.
    'whitenoise.middleware.WhiteNoiseMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'sparekit.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        # Global templates directory is not required since each app uses
        # its own `templates/` folder, but we keep this for flexibility.
        'DIRS': [BASE_DIR / 'templates'],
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

WSGI_APPLICATION = 'sparekit.wsgi.application'

# Database
# SQLite is used locally by default (matches the original spec).
# On Render, set a DATABASE_URL environment variable (Render provides this
# automatically when you attach a PostgreSQL instance) and this switches
# over to Postgres automatically - Render's free web services have
# ephemeral disks, so SQLite's file would be wiped on every restart/redeploy.
import dj_database_url

DATABASES = {
    'default': dj_database_url.config(
        default=f"sqlite:///{BASE_DIR / 'db.sqlite3'}",
        conn_max_age=600,
    )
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
TIME_ZONE = 'Asia/Kolkata'
USE_I18N = True
USE_TZ = True

# Static files (CSS, JavaScript, Images)
STATIC_URL = 'static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'
STATICFILES_DIRS = []

# WhiteNoise: compresses static files and adds cache-busting hashed
# filenames, so Django can serve its own static assets in production
# without needing Nginx/Apache/S3 in front of it.
STORAGES = {
    "default": {
        "BACKEND": "django.core.files.storage.FileSystemStorage",
    },
    "staticfiles": {
        "BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage",
    },
}

# Default primary key field type
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# Redirect URLs used across the app
LOGIN_REDIRECT_URL = '/'
