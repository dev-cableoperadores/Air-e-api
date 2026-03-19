from django.db import models
from inspectores.models import Inspectores

class UbicacionInspector(models.Model):
    inspector = models.OneToOneField(
        Inspectores, 
        on_delete=models.CASCADE, 
        related_name='ubicacion_actual'
    )
    latitud = models.FloatField()
    longitud = models.FloatField()
    precision = models.FloatField(default=0)
    timestamp = models.DateTimeField(auto_now=True)
    activo = models.BooleanField(default=True)

    class Meta:
        db_table = 'rastreo_ubicacion'

    def __str__(self):
        return f"{self.inspector} - ({self.latitud}, {self.longitud})"