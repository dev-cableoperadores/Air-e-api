from django.db import models
from cableoperadores.models import Cableoperadores
from inspectores.models import Inspectores
from API.constants import DEPARTAMENTOS, ESTADO, ESTADO_INICIAL, ELEMENTOS_EXISTENTES, CHOICE_TIPO_POSTE, MATERRIAL, ALTURA, INGRESO

# Tipo de ingreso del proyecto
class AlturaInicialPoste(models.Model):
    proyecto = models.OneToOneField('IngresoProyecto', on_delete=models.CASCADE, primary_key=True, verbose_name="Proyecto")  # , related_name="altura_inicial_poste")
    tipo8 = models.IntegerField(verbose_name="Ingrese cantidad de Poste de Altura 8", default=0)
    tipo9 = models.IntegerField(verbose_name="Ingrese cantidad de Poste de Altura 9", default=0)
    tipo10 = models.IntegerField(verbose_name="Ingrese cantidad de Poste de Altura 10", default=0)
    tipo11 = models.IntegerField(verbose_name="Ingrese cantidad de Poste de Altura 11", default=0)
    tipo12 = models.IntegerField(verbose_name="Ingrese cantidad de Poste de Altura 12", default=0)
    tipo14 = models.IntegerField(verbose_name="Ingrese cantidad de Poste de Altura 14", default=0)
    tipo16 = models.IntegerField(verbose_name="Ingrese cantidad de Poste de Altura 16", default=0)

class IngresoProyecto(models.Model):
    cableoperador = models.ForeignKey(Cableoperadores, on_delete=models.CASCADE,verbose_name="Cableoperador")
    OT_PRST = models.CharField(max_length=100, verbose_name="OT PRST", null=True, blank=True)
    OT_AIRE = models.CharField(max_length=100, verbose_name="OT Air-e", primary_key=True)
    nombre = models.CharField(max_length=100)
    # 
    rechazado_GD = models.BooleanField(default=False, verbose_name="¿Rechazado GD?")
    cancelado = models.BooleanField(default=False, verbose_name="¿Cancelado?")
    incluir_contrato = models.BooleanField(default=False, verbose_name="¿Incluir en Contrato?")
    negado = models.BooleanField(default=False, verbose_name="¿Negado?")
    #
    TipoIngreso = models.CharField(max_length=100, choices=INGRESO, default='Viabilidad')
    # Informacion de la ubicacion
    departamento = models.CharField(max_length=20,choices=DEPARTAMENTOS)
    municipio = models.CharField(max_length=50,verbose_name="Municipio", null=True, blank=True)
    barrio = models.CharField(max_length=50,verbose_name="Barrio", null=True, blank=True)
    # Fechas
    fecha_inicio = models.DateField(null=True, blank=True)
    fecha_fin = models.DateField(null=True, blank=True)
    fecha_confirmacion_fin = models.DateField(null=True, blank=True)
    fecha_radicacion_prst = models.DateField(null=True, blank=True)
    fecha_revision_doc = models.DateField(null=True, blank=True)
    fecha_entrega_coordinador = models.DateField(null=True, blank=True, auto_now_add=True)
    estado_ingreso = models.CharField(max_length=100, choices=ESTADO, default='En_proceso', verbose_name="Registro de estado del proyecto", null=True, blank=True)
    observaciones = models.TextField(max_length=1000, null=True, blank=True)
    class Meta:
        db_table = "ingreso_proyecto"
    def __str__(self):
        return self.OT_AIRE
    
class Cable(models.Model):
    # La clave OneToOneField asegura que solo haya un registro de Cable por Contrato
    proyecto = models.OneToOneField('Proyectos', on_delete=models.CASCADE, primary_key=True, to_field='datos_ingreso', verbose_name="Proyecto Asociado")
    tipo8 = models.PositiveIntegerField(verbose_name="8 metros", default=0)
    tipo10 = models.PositiveIntegerField(verbose_name="10 metros", default=0)
    tipo12 = models.PositiveIntegerField(verbose_name="12 metros", default=0)
    tipo14 = models.PositiveIntegerField(verbose_name="14 metros", default=0)
    tipo15 = models.PositiveIntegerField(verbose_name="15 metros", default=0)
    tipo16 = models.PositiveIntegerField(verbose_name="16 metros", default=0)
    tipo20 = models.PositiveIntegerField(verbose_name="20 metros", default=0)
    class Meta:
        db_table = "Cables_proyecto"
    def __str__(self):
        return f"Cables de Proyecto {self.proyecto.datos_ingreso.nombre}"

class Caja_empalme(models.Model):
    proyecto = models.OneToOneField('Proyectos', on_delete=models.CASCADE, primary_key=True, to_field='datos_ingreso', verbose_name="Proyecto Asociado")
    tipo8 = models.PositiveIntegerField(verbose_name="8 metros", default=0)
    tipo10 = models.PositiveIntegerField(verbose_name="10 metros", default=0)
    tipo12 = models.PositiveIntegerField(verbose_name="12 metros", default=0)
    tipo14 = models.PositiveIntegerField(verbose_name="14 metros", default=0)
    tipo15 = models.PositiveIntegerField(verbose_name="15 metros", default=0)
    tipo16 = models.PositiveIntegerField(verbose_name="16 metros", default=0)
    tipo20 = models.PositiveIntegerField(verbose_name="20 metros", default=0)
    class Meta:
        db_table = "Cajas_empalme_proyectos"
    def __str__(self):
        return f"Cajas de Proyecto {self.proyecto.datos_ingreso.nombre}"

class Reserva(models.Model):
    proyecto = models.OneToOneField('Proyectos', on_delete=models.CASCADE, primary_key=True, to_field='datos_ingreso', verbose_name="Proyecto Asociado")
    tipo8 = models.PositiveIntegerField(verbose_name="8 metros", default=0)
    tipo10 = models.PositiveIntegerField(verbose_name="10 metros", default=0)
    tipo12 = models.PositiveIntegerField(verbose_name="12 metros", default=0)
    tipo14 = models.PositiveIntegerField(verbose_name="14 metros", default=0)
    tipo15 = models.PositiveIntegerField(verbose_name="15 metros", default=0)
    tipo16 = models.PositiveIntegerField(verbose_name="16 metros", default=0)
    tipo20 = models.PositiveIntegerField(verbose_name="20 metros", default=0)
    class Meta:
        db_table = "Reservas_proyectos"

    def __str__(self):
        return f"Reservas de Proyecto {self.proyecto.datos_ingreso.nombre}"

class Nap(models.Model):
    proyecto = models.OneToOneField('Proyectos', on_delete=models.CASCADE, primary_key=True, to_field='datos_ingreso',verbose_name="Proyecto Asociado")
    tipo8 = models.PositiveIntegerField(verbose_name="8 metros", default=0)
    tipo10 = models.PositiveIntegerField(verbose_name="10 metros", default=0)
    tipo12 = models.PositiveIntegerField(verbose_name="12 metros", default=0)
    tipo14 = models.PositiveIntegerField(verbose_name="14 metros", default=0)
    tipo15 = models.PositiveIntegerField(verbose_name="15 metros", default=0)
    tipo16 = models.PositiveIntegerField(verbose_name="16 metros", default=0)
    tipo20 = models.PositiveIntegerField(verbose_name="20 metros", default=0)
    class Meta:
        db_table = "Naps_proyectos"

class AlturaFinalPoste(models.Model):
    proyecto = models.OneToOneField('Proyectos', on_delete=models.CASCADE, primary_key=True, verbose_name="Proyecto")  # , related_name="altura_inicial_poste")
    tipo8 = models.IntegerField(verbose_name="Ingrese cantidad de Poste de Altura 8", default=0)
    tipo9 = models.IntegerField(verbose_name="Ingrese cantidad de Poste de Altura 9", default=0)
    tipo10 = models.IntegerField(verbose_name="Ingrese cantidad de Poste de Altura 10", default=0)
    tipo11 = models.IntegerField(verbose_name="Ingrese cantidad de Poste de Altura 11", default=0)
    tipo12 = models.IntegerField(verbose_name="Ingrese cantidad de Poste de Altura 12", default=0)
    tipo14 = models.IntegerField(verbose_name="Ingrese cantidad de Poste de Altura 14", default=0)
    tipo16 = models.IntegerField(verbose_name="Ingrese cantidad de Poste de Altura 16", default=0)

class Proyectos(models.Model):
    datos_ingreso = models.OneToOneField(IngresoProyecto, on_delete=models.CASCADE, to_field='OT_AIRE', db_column='datos_ingreso_id', primary_key=True)
    inspector_responsable = models.ForeignKey(
        Inspectores, 
        on_delete=models.SET_NULL, # O CASCADE, dependiendo de tu lógica
        null=True, 
        blank=True,
        verbose_name="Inspector Responsable",
        related_name='proyectos'
    )
    estado_inicial = models.CharField(max_length=100, choices=ESTADO_INICIAL, default='gesionar_escritorio')
    estado_actual = models.CharField(max_length=100)
    fecha_inspeccion = models.DateField(null=True, blank=True)
    fecha_analisis_inspeccion = models.DateField(null=True, blank=True)
    fecha_entrega_pj = models.DateField(null=True, blank=True)
    fecha_notificacion_prst = models.DateField(null=True, blank=True)
    class Meta:
        db_table = "Proyectos"
    def __str__(self):
        return f"Proyecto {self.datos_ingreso.OT_AIRE}"
    

from inspectores.models import KMZImport
# Modelo para registrar los proyectos de inspección, con su información general, asignación de brigadas y estado de inspección  
class ProyectosInspeccion(models.Model):
    nombre = models.CharField(max_length=100, null=True, blank=True)
    kmzimport = models.ForeignKey(KMZImport, on_delete=models.CASCADE)
    brigadas_asignadas = models.ManyToManyField(Inspectores, related_name='inspecciones_proyectos')
    inspeccionado = models.BooleanField(default=False)
    fecha_asignacion = models.DateTimeField(auto_now_add=True)
    fecha_inspeccion = models.DateTimeField(null=True, blank=True)
    class Meta:
        db_table = "Proyectos_Inspeccion"
    def __str__(self):
        return self.kmzimport.filename
    
# inventario para registrar los postes y elementos inspeccionados del proyecto
class InventarioGeneral(models.Model):
    proyecto = models.ForeignKey(ProyectosInspeccion, on_delete=models.CASCADE)
    fecha = models.DateField(auto_now_add=True)
    brigada_responsable = models.ForeignKey(Inspectores, on_delete=models.PROTECT)
    numero_poste_en_plano = models.CharField(max_length=10)
    coordenada = models.CharField(max_length=100)
    elementos_existentes = models.CharField(max_length=255, choices=ELEMENTOS_EXISTENTES, null=True, blank=True)
    tipo_poste = models.CharField(max_length=100, choices=CHOICE_TIPO_POSTE)
    material = models.CharField(max_length=100, choices=MATERRIAL)
    altura = models.FloatField(choices=ALTURA)
    cantidad_prst = models.IntegerField()
    observaciones = models.TextField(max_length=1000, null=True, blank=True)
    # ruta de las fotos de los postes inspeccionados
    rf1 = models.URLField(max_length=500, null=True, blank=True)
    rf2 = models.URLField(max_length=500, null=True, blank=True)
    rf3 = models.URLField(max_length=500, null=True, blank=True)

    class Meta:
        db_table = "Inventario_Proyectos"
    
    def __str__(self):
        return f"{self.proyecto} - {self.fecha}"

# prsts de los proyectos inspeccionados
class PrstsInspeccionados(models.Model):
    inventario = models.ForeignKey(InventarioGeneral, on_delete=models.CASCADE)
    cableoperador = models.ForeignKey(Cableoperadores, on_delete=models.CASCADE)
    cable = models.IntegerField(default=0)
    caja_empalme = models.IntegerField(default=0)
    reserva = models.IntegerField(default=0)
    nap = models.IntegerField(default=0)
    stp = models.IntegerField(default=0)
    bajante = models.IntegerField(default=0)
    amplificador = models.IntegerField(default=0)
    fuentes = models.IntegerField(default=0)
    receptor_optico = models.IntegerField(default=0)
    antena = models.IntegerField(default=0)
    gabinete = models.IntegerField(default=0)
    otro = models.IntegerField(default=0)
    # ruta de las fotos de los prsts inspeccionados
    rf1 = models.URLField(max_length=500, null=True, blank=True)
    rf2 = models.URLField(max_length=500, null=True, blank=True)
    observaciones = models.TextField(max_length=1000, null=True, blank=True)
    class Meta:
        db_table = "Prsts_Inspeccionados"
    
    def __str__(self):
        return f"{self.inventario} - {self.cableoperador.nombre}"
    
class Notificacion(models.Model):
    usuario   = models.ForeignKey('auth.User', on_delete=models.CASCADE, related_name='notificaciones')
    titulo    = models.CharField(max_length=200)
    mensaje   = models.TextField()
    leida     = models.BooleanField(default=False)
    creada_en = models.DateTimeField(auto_now_add=True)
    proyecto  = models.ForeignKey(ProyectosInspeccion, on_delete=models.CASCADE, null=True, blank=True, related_name='notificaciones')

    class Meta:
        db_table = 'Notificaciones'
        ordering = ['-creada_en']