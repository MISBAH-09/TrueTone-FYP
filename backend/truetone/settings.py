"""
TrueTone Django Settings
"""
import os
from dotenv import load_dotenv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# Load environment variables from a local .env file for development
load_dotenv(BASE_DIR / '.env', override=True)

SECRET_KEY = os.environ.get('SECRET_KEY', 'truetone-dev-key-change-in-production-2026')

# DEBUG defaults to False; enable only via .env for local development (DEBUG=True)
DEBUG = os.environ.get('DEBUG', 'False').lower() in ('1', 'true', 'yes')

_allowed = os.environ.get('ALLOWED_HOSTS', 'localhost,127.0.0.1,testserver').strip()
ALLOWED_HOSTS = [h.strip() for h in _allowed.split(',') if h.strip()] or ['localhost', '127.0.0.1', 'testserver']
if DEBUG and 'testserver' not in ALLOWED_HOSTS:
    ALLOWED_HOSTS.append('testserver')

INSTALLED_APPS = [
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.staticfiles',
    'rest_framework',
    'drf_yasg',
    'models_api',
    'Users',
    'Recommendations',
    'Scanner',
    'Chatbot',
    'Catalog',
]

MIDDLEWARE = [
    'models_api.middleware.CORSMiddleware',
    'django.middleware.common.CommonMiddleware',
]

ROOT_URLCONF = 'truetone.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
            ],
        },
    },
]

WSGI_APPLICATION = 'truetone.wsgi.application'

# Database configuration: prefer a DATABASE_URL (e.g. from Supabase). If not
# provided, fall back to individual DB_* environment variables and default to
# PostgreSQL.
# try:
#     import dj_database_url
# except Exception:
#     dj_database_url = None

# DATABASE_URL = os.environ.get('DATABASE_URL')
# if DATABASE_URL and dj_database_url is not None:
#     DATABASES = {
#         'default': dj_database_url.parse(DATABASE_URL, conn_max_age=600),
#     }
# else:
#     DATABASES = {
#         'default': {
#             'ENGINE': os.environ.get('DB_ENGINE', 'django.db.backends.postgresql'),
#             'NAME': os.environ.get('DB_NAME', 'TrueTone'),
#             'USER': os.environ.get('DB_USER', 'postgres'),
#             'PASSWORD': os.environ.get('DB_PASSWORD', ''),
#             'HOST': os.environ.get('DB_HOST', 'localhost'),
#             'PORT': os.environ.get('DB_PORT', '5432'),
#         }
#     }


# Database configuration
try:
    import dj_database_url
except ImportError:
    dj_database_url = None

DATABASE_URL = os.environ.get('DATABASE_URL')

if DATABASE_URL and dj_database_url is not None:
    DATABASES = {
        'default': dj_database_url.parse(
            DATABASE_URL,
            conn_max_age=0,
        ),
    }
else:
    DATABASES = {
        'default': {
            'ENGINE': os.environ.get(
                'DB_ENGINE',
                'django.db.backends.postgresql'
            ),
            'NAME': os.environ.get('DB_NAME', 'TrueTone'),
            'USER': os.environ.get('DB_USER', 'postgres'),
            'PASSWORD': os.environ.get('DB_PASSWORD', ''),
            'HOST': os.environ.get('DB_HOST', 'localhost'),
            'PORT': os.environ.get('DB_PORT', '5432'),
            'CONN_MAX_AGE': 0,
        }
    }


REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [],
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.AllowAny',
    ],
    'EXCEPTION_HANDLER': 'Users.exception_handler.custom_exception_handler',
    'DEFAULT_THROTTLE_RATES': {
        'password_recovery': '20/hour',
        'password_recovery_setup': '30/hour',
    },
}

LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'Asia/Karachi'
USE_TZ = True

STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR / 'static']
STATIC_ROOT = BASE_DIR / 'staticfiles'

MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

DATA_UPLOAD_MAX_MEMORY_SIZE = 10 * 1024 * 1024  # 10 MB
FILE_UPLOAD_MAX_MEMORY_SIZE = 10 * 1024 * 1024

LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'verbose': {
            'format': '{asctime} [{levelname}] {name} — {message}',
            'style': '{',
        },
    },
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
            'formatter': 'verbose',
        },
    },
    'loggers': {
        'truetone': {
            'handlers': ['console'],
            'level': 'INFO',
        },
        'models_api': {
            'handlers': ['console'],
            'level': 'INFO',
        },
        'Users': {
            'handlers': ['console'],
            'level': 'INFO',
        },
    },
}
SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')
CSRF_TRUSTED_ORIGINS = [o.strip() for o in os.environ.get('CSRF_TRUSTED_ORIGINS', '').split(',') if o.strip()]