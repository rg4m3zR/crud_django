# Autor: Richard Gamez
# Cedula: 21149050
# Actividad sumativa I - Programación V
# Fecha: 07/02/26

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mi_tienda.settings')

application = get_wsgi_application()
