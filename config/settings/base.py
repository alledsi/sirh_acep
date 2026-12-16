"""Settings communs (dev + prod) pour SIRH ACEP."""
from pathlib import Path

import environ

# ---------- Paths ----------
BASE_DIR = Path(__file__).resolve().parent.parent.parent

# ---------- Environnement ----------
env = environ.Env(
    DEBUG=(bool, False),
    ALLOWED_HOSTS=(list, []),
    USE_X_FORWARDED_FOR=(bool, True),
)
environ.Env.read_env(BASE_DIR / '.env')

SECRET_KEY = env('SECRET_KEY')
DEBUG = env('DEBUG')
ALLOWED_HOSTS = env('ALLOWED_HOSTS')

# ---------- Apps ----------
DJANGO_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
]

LOCAL_APPS = [
    'apps.core',
    'apps.organization',
    'apps.employees',
    'apps.attendance',
    'apps.planning',
    'apps.reporting',
]

INSTALLED_APPS = DJANGO_APPS + LOCAL_APPS

# ---------- Middleware ----------
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
    # Force la saisie d'email pour tout utilisateur connecté sans email
    'apps.core.middleware.RequireEmailMiddleware',
]

ROOT_URLCONF = 'config.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
                'apps.core.context_processors.user_roles',
                'apps.core.context_processors.broadcast_message',
                'apps.core.context_processors.festive_mode',
                'apps.employees.context_processors.todays_birthdays',
            ],
        },
    },
]

WSGI_APPLICATION = 'config.wsgi.application'

# ---------- Base de données ----------
DATABASES = {
    'default': env.db('DATABASE_URL', default='sqlite:///' + str(BASE_DIR / 'db.sqlite3')),
}

# ---------- Authentification ----------
AUTH_USER_MODEL = 'core.User'

# ---------- Sessions / Déconnexion automatique ----------
# L'utilisateur est déconnecté après 2h d'inactivité.
# Chaque requête repousse l'expiration (sliding expiration).
SESSION_COOKIE_AGE = 2 * 60 * 60                    # 2 heures en secondes
SESSION_SAVE_EVERY_REQUEST = True                   # reset du timer à chaque action
SESSION_EXPIRE_AT_BROWSER_CLOSE = True              # ferme aussi la session à la fermeture du navigateur

AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
        'OPTIONS': {'min_length': 8},
    },
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]
# Pas d'expiration automatique du mot de passe (politique ACEP).

LOGIN_URL = 'core:login'
LOGIN_REDIRECT_URL = 'core:home'
LOGOUT_REDIRECT_URL = 'core:login'

# ---------- Internationalisation ----------
LANGUAGE_CODE = 'fr-fr'
TIME_ZONE = 'Africa/Dakar'
USE_I18N = True
USE_TZ = True

# ---------- Fichiers statiques ----------
STATIC_URL = '/static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'
STATICFILES_DIRS = [BASE_DIR / 'static']
STORAGES = {
    'default': {'BACKEND': 'django.core.files.storage.FileSystemStorage'},
    'staticfiles': {
        'BACKEND': 'whitenoise.storage.CompressedManifestStaticFilesStorage',
    },
}

# ---------- Médias (photos employés, etc.) ----------
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

# ---------- Pointage : résolution IP ----------
# Si Django est derrière un reverse proxy (nginx), l'IP réelle est dans X-Forwarded-For
USE_X_FORWARDED_FOR = env('USE_X_FORWARDED_FOR')

# ---------- Divers ----------
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
