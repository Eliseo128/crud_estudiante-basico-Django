from django.db import models

class Estudiante(models.Model):
    nombre = models.CharField(max_length=50)
    telefono = models.CharField(max_length=10)

    def __str__(self):
        return f'Estudiante: {self.nombre} {self.telefono}'