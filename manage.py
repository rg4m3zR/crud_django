#!/usr/bin/env python
# Autor: Richard Gamez
# Cedula: 21149050
# Actividad sumativa I - Programación V
# Fecha: 07/02/26
"""Utilidad de línea de comandos de Django para tareas administrativas."""
import os
import sys


def main():
    """Ejecutar tareas administrativas."""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mi_tienda.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "No se pudo importar Django. ¿Estás segura de que está instalado y "
            "¿Disponible en tu variable de entorno PYTHONPATH? ¿Lo hiciste? "
            "¿Olvidaste activar un entorno virtual?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()