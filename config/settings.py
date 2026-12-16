import os
SECRET_KEY=os.getenv('SECRET_KEY','dev-secret')
DEBUG=os.getenv('DEBUG','1')=='1'
ALLOWED_HOSTS=['*']
INSTALLED_APPS=['django.contrib.contenttypes','django.contrib.auth','rest_framework','pipeline']
MIDDLEWARE=[]
ROOT_URLCONF='config.urls'
DATABASES={'default':{'ENGINE':'django.db.backends.postgresql','NAME':os.getenv('POSTGRES_DB','pipeline'),'USER':os.getenv('POSTGRES_USER','pipeline'),'PASSWORD':os.getenv('POSTGRES_PASSWORD','pipeline'),'HOST':os.getenv('POSTGRES_HOST','db'),'PORT':'5432'}}
USE_TZ=True
DEFAULT_AUTO_FIELD='django.db.models.BigAutoField'
CELERY_BROKER_URL=os.getenv('CELERY_BROKER_URL','redis://redis:6379/0')
CELERY_RESULT_BACKEND=os.getenv('CELERY_RESULT_BACKEND','redis://redis:6379/0')
