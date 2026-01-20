from django.db import models
from cableoperadores.models import Cableoperadores
# Create your models here.

MATERIALES_POSTE = [
    ('Madera', 'Madera'),
    ('Concreto', 'Concreto'),
    ('Metalico', 'Metálico'),
    ('Prefabricado', 'Prefabricado'),
    ('Fibra', 'Fibra'),
]
TIPO_POSTE = [
    ('BT', 'BT'),
    ('MT', 'MT'),
    ('MT-BT', 'MT-BT'),
    ('torre_str', 'Torre STR'),
    ('sin_identificar', 'Sin Identificar'),
]

DEPARTAMENTOS = [
    ('atlantico', 'ATLANTICO'),
    ('magdalena', 'MAGDALENA'),
    ('la_guajira', 'LA GUAJIRA'),
]
FUENTE_USOS = [
    ('Contrato', 'Contrato'),
    ('Legalizacion', 'Legalizacion'),
    ('Viabilidad', 'Viabilidad'),
]
TIPO_COORDENADA = [
    ('Real', 'Real'),
    ('Ficticio', 'Ficticio'),
]
TIPO_ELEMENTO = [
    ('Cable', 'Cable'),
    ('Caja_empalme', 'Caja empalme'),
    ('Nap', 'NAP'),
    ('Reserva', 'Reserva'),
    ('Cruce_americano', 'Cruce americano'),
    ('Gabinete', 'Gabinete'),
    ('Fuentes', 'Fuentes'),
    ('Antena', 'Antena'),
    ('Antena_bts', 'Antena BTS'),
    ('Bajante', 'Bajante'),
    ('brazo_extensor', 'Brazo extensor'),
]

class Postes(models.Model):
    object_id = models.IntegerField()
    shape = models.CharField(max_length=255)
    globalid = models.CharField(max_length=255, null=True, blank=True)
    fecha_brigada = models.DateField(null=True, blank=True)
    numero_poste = models.CharField(max_length=100)
    elementos_existentes = models.CharField(max_length=255, null=True, blank=True)
    codigo_poste = models.BigIntegerField(null=True, blank=True)
    material_poste = models.CharField(max_length=100, null=True, blank=True, choices=MATERIALES_POSTE)
    tipo_poste = models.CharField(max_length=100, null=True, blank=True, choices=TIPO_POSTE)
    altura_poste = models.FloatField(null=True, blank=True)
    departamento = models.CharField(max_length=100, choices=DEPARTAMENTOS)
    municipio = models.CharField(max_length=100, null=True, blank=True)
    cantidad_prst = models.IntegerField(default=0)
    cableoperador = models.ForeignKey(Cableoperadores, on_delete=models.CASCADE)
    tipo_elemento = models.CharField(max_length=100, null=True, blank=True, choices=TIPO_ELEMENTO)
    cantidad_elemento = models.IntegerField(null=True, blank=True)
    factor_multiplicador = models.IntegerField(null=True, blank=True)
    fecha_de_alta = models.DateField(null=True, blank=True)
    fuente_de_usos = models.CharField(max_length=255, null=True, blank=True, choices=FUENTE_USOS)
    tipo_coordenada = models.CharField(max_length=100, choices=TIPO_COORDENADA)
    nombre_proyecto = models.CharField(max_length=255, null=True, blank=True)
    ot_aire = models.CharField(max_length=100, null=True, blank=True)
    observaciones = models.TextField(null=True, blank=True)
    rf1 = models.URLField(max_length=500, null=True, blank=True)
    rf2 = models.URLField(max_length=500, null=True, blank=True)
    rf3 = models.URLField(max_length=500, null=True, blank=True)
    coordenada_x = models.DecimalField(max_digits=9, decimal_places=6)
    coordenada_y = models.DecimalField(max_digits=9, decimal_places=6)
    fuente_de_datos = models.CharField(max_length=255, null=True, blank=True)
    estado_proyecto = models.CharField(max_length=100, null=True, blank=True)
    mes_viabilidad = models.CharField(max_length=50, null=True, blank=True)
    