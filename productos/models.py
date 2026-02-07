# Autor: Richard Gamez
# Cedula: 21149050
# Actividad sumativa I - Programación V
# Fecha: 07/02/26

from django.db import models

class Producto(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField()
    
    def __str__(self):
        return self.nombre