from .common import *
from datetime import timedelta

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = 'django-insecure-_ptip_!kdr2n!evuhqudm=siw479qh6hdghlv%s#zl$^%)8ie('

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = False


# Database
# https://docs.djangoproject.com/en/6.1/ref/settings/#databases

DATABASES = {
    'default': {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": configValues['DB_NAME'],
        "USER": configValues['DB_USER'],
        "PASSWORD": configValues['DB_PASSWORD'],
        "HOST": configValues['DB_HOST'],
        "PORT": configValues['DB_PORT'],
    }
}


SIMPLE_JWT = {
    "ACCESS_TOKEN_LIFETIME": timedelta(minutes=15),
    "REFRESH_TOKEN_LIFETIME": timedelta(days=7),
    "ROTATE_REFRESH_TOKENS": True,
    "BLACKLIST_AFTER_ROTATION": True,
    'SIGNING_KEY': configValues['JWT_SIGNING_KEY'],
    'ALGORITHM': 'HS256',
    "AUTH_HEADER_TYPES": ("Bearer",),
}
