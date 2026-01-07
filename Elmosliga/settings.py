"""
Django settings for Elmosliga project.
"""

from pathlib import Path
import os
from dotenv import load_dotenv
from datetime import timedelta
import dj_database_url
from django.templatetags.static import static


# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = os.getenv("DJANGO_SECRET_KEY", "django-insecure-changeme")

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = os.getenv('DJANGO_DEBUG', 'False') == 'True'

# Parse ALLOWED_HOSTS from environment variable
ALLOWED_HOSTS = [
    host.strip()
    for host in os.getenv("DJANGO_ALLOWED_HOSTS", "").split(",")
    if host.strip()
]
# Application definition
INSTALLED_APPS = [
    "unfold",  # before django.contrib.admin
    "unfold.contrib.filters",  # optional, if special filters are needed
    "unfold.contrib.forms",  # optional, if special form elements are needed
    "unfold.contrib.inlines",  # optional, if special inlines are needed
    "unfold.contrib.import_export",  # optional, if django-import-export package is used
    "unfold.contrib.guardian",  # optional, if django-guardian package is used
    "unfold.contrib.simple_history",  # optional, if django-simple-history package is used
    "unfold.contrib.location_field",  # optional, if django-location-field package is used
    "unfold.contrib.constance",
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "corsheaders",
    "accounts",
    "League",
    "rest_framework",
    "rest_framework.authtoken",
    "rest_framework_simplejwt",
    "rest_framework_simplejwt.token_blacklist",
    "mail_templated",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "corsheaders.middleware.CorsMiddleware",
    "django.middleware.common.CommonMiddleware",
    'whitenoise.middleware.WhiteNoiseMiddleware',
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "Elmosliga.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "Elmosliga.wsgi.application"
if os.getenv("DATABASE_URL"):
    # Production: Use DATABASE_URL from environment
    DATABASES = {
        "default": dj_database_url.config(
            default=os.getenv("DATABASE_URL"),
            conn_max_age=600,
            conn_health_checks=True,
        )
    }
else:
    # Development: Use SQLite
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.sqlite3",
            "NAME": BASE_DIR / "db.sqlite3",
        }
    }

# Password validation
# https://docs.djangoproject.com/en/6.0/ref/settings/#auth-password-validators

AUTH_PASSWORD_VALIDATORS = [
    {
        "NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.MinimumLengthValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.CommonPasswordValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.NumericPasswordValidator",
    },
]


# Internationalization
# https://docs.djangoproject.com/en/6.0/topics/i18n/

LANGUAGE_CODE = "en-us"

TIME_ZONE = "UTC"

USE_I18N = True

USE_TZ = True


# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/6.0/howto/static-files/

STATIC_URL = '/public/static/'
STATIC_ROOT = os.path.join(BASE_DIR, "public", "static")
MEDIA_URL = '/public/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, "public", "media")

STATICFILES_DIRS = [
    BASE_DIR / "staticfiles",
]

# User Model
AUTH_USER_MODEL = "accounts.User"

# REst Settings:
REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": [
        "rest_framework.authentication.TokenAuthentication",
        "rest_framework_simplejwt.authentication.JWTAuthentication",
    ],
}

SIMPLE_JWT = {
    "ACCESS_TOKEN_LIFETIME": timedelta(minutes=60),
    "REFRESH_TOKEN_LIFETIME": timedelta(days=7),
    "ROTATE_REFRESH_TOKENS": True,
    "BLACKLIST_AFTER_ROTATION": True,
}

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

EMAIL_BACKEND = "django.core.mail.backends.smtp.EmailBackend"
EMAIL_HOST = "smtp.gmail.com"
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = os.getenv("EMAIL_HOST_USER")
EMAIL_HOST_PASSWORD = os.getenv("EMAIL_HOST_PASSWORD")
DEFAULT_FROM_EMAIL = "Elmosliga <amirmybb@gmail.com>"


CORS_ALLOW_ALL_ORIGINS = False  # Never use True in production
CORS_ALLOW_CREDENTIALS = True  # Important for auth cookies/tokens

CORS_ALLOWED_ORIGINS = [
    "http://localhost:5173",
    "http://localhost:3000",
    "http://127.0.0.1:5173",
    "http://127.0.0.1:3000",
    "https://senamir.runflare.run",
    "http://senamir.runflare.run",
    "https://elmosliga.runflare.run",
    "http://elmosliga.runflare.run",
]
CORS_ALLOWED_ORIGIN_REGEXES = [
    r"^https://.*\.runflare\.run$",
]
CSRF_TRUSTED_ORIGINS = [
    "https://senamir.runflare.run",
    "http://senamir.runflare.run",
    "https://elmosliga.runflare.run",
    "http://elmosliga.runflare.run",
]

SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')
SECURE_SSL_REDIRECT = False


# Frontend URL for redirects
FRONTEND_URL = os.getenv("FRONTEND_URL", "http://localhost:5173")

# STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'



UNFOLD = {
    "SITE_TITLE": "Elmosliga Admin",
    "SITE_HEADER": "Elmosliga Administration",
    "SITE_URL": "/",
    "SITE_ICON": {
        "light": lambda request: static("logo-light.svg"),  # Optional
        "dark": lambda request: static("logo-dark.svg"),    # Optional
    },
    "SITE_LOGO": {
        "light": lambda request: static("logo-light.svg"),  # Optional
        "dark": lambda request: static("logo-dark.svg"),    # Optional
    },
    "SITE_SYMBOL": "sports_soccer",  # Icon for sidebar
    "SHOW_HISTORY": True,
    "SHOW_VIEW_ON_SITE": True,
    "ENVIRONMENT": "Elmosliga Admin Panel",
    "DASHBOARD_CALLBACK": None,
    "LOGIN": {
        "image": lambda request: static("login-bg.jpg"),  # Optional
    },
    "STYLES": [
        lambda request: static("css/custom-admin.css"),  # Optional: your custom CSS
    ],
    "SCRIPTS": [
        lambda request: static("js/custom-admin.js"),  # Optional: your custom JS
    ],
    "COLORS": {
        "primary": {
            "50": "250 245 255",
            "100": "243 232 255",
            "200": "233 213 255",
            "300": "216 180 254",
            "400": "192 132 252",
            "500": "168 85 247",
            "600": "147 51 234",
            "700": "126 34 206",
            "800": "107 33 168",
            "900": "88 28 135",
        },
    },
    "EXTENSIONS": {
        "modeltranslation": {
            "flags": {
                "en": "🇬🇧",
                "fr": "🇫🇷",
                "nl": "🇧🇪",
            },
        },
    },
    "SIDEBAR": {
        "show_search": True,
        "show_all_applications": True,
        "navigation": [
            {
                "title": "Navigation",
                "separator": True,
                "items": [
                    {
                        "title": "Dashboard",
                        "icon": "dashboard",
                        "link": lambda request: "/admin/",
                    },
                ],
            },
            {
                "title": "User Management",
                "separator": True,
                "items": [
                    {
                        "title": "Users",
                        "icon": "people",
                        "link": lambda request: "/admin/accounts/user/",
                    },
                    {
                        "title": "Profiles",
                        "icon": "person",
                        "link": lambda request: "/admin/accounts/profile/",
                    },
                ],
            },
            {
                "title": "League Management",
                "separator": True,
                "items": [
                    {
                        "title": "Leagues",
                        "icon": "emoji_events",
                        "link": lambda request: "/admin/League/league/",
                    },
                    {
                        "title": "Teams",
                        "icon": "groups",
                        "link": lambda request: "/admin/League/team/",
                    },
                    {
                        "title": "Predictions",
                        "icon": "assessment",
                        "link": lambda request: "/admin/League/prediction/",
                    },
                    {
                        "title": "Results",
                        "icon": "military_tech",
                        "link": lambda request: "/admin/League/leagueresult/",
                    },
                ],
            },
        ],
    },
}