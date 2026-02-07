"""
Configuración de URL para el proyecto mi_tienda.
"""
# Autor: Richard Gamez
# Cedula: 21149050
# Actividad sumativa I - Programación V
# Fecha: 07/02/26

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('productos.urls')),
]