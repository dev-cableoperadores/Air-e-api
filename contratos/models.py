from django.db import models
from cableoperadores.models import Cableoperadores
from django.core.exceptions import ValidationError
from API.constants import ESTADOS_CONTRATO, VIGENCIA_AMPARO_CHOICES, MONTO_ASEGURADO_POLIZA_CHOICES, TIPO_FECHA_RADICACION_CONTRATO
# Create your models here.

"""Se definen los modelos para registrar los usos por contrato, incluyendo los cables, cajas de empalme, reservas y NAPs asociados a cada contrato."""
class Cable(models.Model):
    # La clave OneToOneField asegura que solo haya un registro de Cable por Contrato
    contrato = models.OneToOneField('Contratos', on_delete=models.CASCADE, primary_key=True, verbose_name="Contrato Asociado")
    tipo8 = models.PositiveIntegerField(verbose_name="8 metros", default=0)
    tipo10 = models.PositiveIntegerField(verbose_name="10 metros", default=0)
    tipo12 = models.PositiveIntegerField(verbose_name="12 metros", default=0)
    tipo14 = models.PositiveIntegerField(verbose_name="14 metros", default=0)
    tipo15 = models.PositiveIntegerField(verbose_name="15 metros", default=0)
    tipo16 = models.PositiveIntegerField(verbose_name="16 metros", default=0)
    tipo20 = models.PositiveIntegerField(verbose_name="20 metros", default=0)
    class Meta:
        db_table = "Cables"
    def __str__(self):
        return f"Cables de Contrato {self.contrato.cableoperador.nombre}"

class Caja_empalme(models.Model):
    contrato = models.OneToOneField('Contratos', on_delete=models.CASCADE, primary_key=True, verbose_name="Contrato Asociado")
    tipo8 = models.PositiveIntegerField(verbose_name="8 metros", default=0)
    tipo10 = models.PositiveIntegerField(verbose_name="10 metros", default=0)
    tipo12 = models.PositiveIntegerField(verbose_name="12 metros", default=0)
    tipo14 = models.PositiveIntegerField(verbose_name="14 metros", default=0)
    tipo15 = models.PositiveIntegerField(verbose_name="15 metros", default=0)
    tipo16 = models.PositiveIntegerField(verbose_name="16 metros", default=0)
    tipo20 = models.PositiveIntegerField(verbose_name="20 metros", default=0)
    class Meta:
        db_table = "Cajas_empalme"
    def __str__(self):
        return f"Cajas de Contrato {self.contrato.cableoperador.nombre}"

class Reserva(models.Model):
    contrato = models.OneToOneField('Contratos', on_delete=models.CASCADE, primary_key=True,verbose_name="Contrato Asociado")
    tipo8 = models.PositiveIntegerField(verbose_name="8 metros", default=0)
    tipo10 = models.PositiveIntegerField(verbose_name="10 metros", default=0)
    tipo12 = models.PositiveIntegerField(verbose_name="12 metros", default=0)
    tipo14 = models.PositiveIntegerField(verbose_name="14 metros", default=0)
    tipo15 = models.PositiveIntegerField(verbose_name="15 metros", default=0)
    tipo16 = models.PositiveIntegerField(verbose_name="16 metros", default=0)
    tipo20 = models.PositiveIntegerField(verbose_name="20 metros", default=0)
    class Meta:
        db_table = "Reservas"

    def __str__(self):
        return f"Reservas de Contrato {self.contrato.cableoperador.nombre}"

class Nap(models.Model):
    contrato = models.OneToOneField('Contratos', on_delete=models.CASCADE, primary_key=True,verbose_name="Contrato Asociado")
    tipo8 = models.PositiveIntegerField(verbose_name="8 metros", default=0)
    tipo10 = models.PositiveIntegerField(verbose_name="10 metros", default=0)
    tipo12 = models.PositiveIntegerField(verbose_name="12 metros", default=0)
    tipo14 = models.PositiveIntegerField(verbose_name="14 metros", default=0)
    tipo15 = models.PositiveIntegerField(verbose_name="15 metros", default=0)
    tipo16 = models.PositiveIntegerField(verbose_name="16 metros", default=0)
    tipo20 = models.PositiveIntegerField(verbose_name="20 metros", default=0)
    class Meta:
        db_table = "Naps"
    def __str__(self):
        return f"Reservas de Contrato {self.contrato.cableoperador.nombre}"

class Contratos(models.Model):
    cableoperador = models.ForeignKey(Cableoperadores, on_delete=models.PROTECT)
    estado_contrato = models.CharField(max_length=100, choices=ESTADOS_CONTRATO, verbose_name="Estado de Contrato")
    duracion_anos = models.IntegerField(verbose_name="Duración en años", default=0)
    inicio_vigencia = models.DateField(blank=True, null=True)
    fin_vigencia = models.DateField(blank=True, null=True)
    valor_contrato = models.DecimalField(max_digits=20, decimal_places=2, verbose_name="Valor del Contrato", default=0)
    # Campos para la Póliza de Cumplimiento
    numero_poliza_cumplimiento = models.CharField(max_length=100, blank=True, null=True, verbose_name="Número de Póliza")
    vigencia_amparo_poliza_cumplimiento = models.CharField(max_length=100, blank=True, null=True, choices=VIGENCIA_AMPARO_CHOICES, verbose_name="Vigencia de Amparo")
    inicio_vigencia_poliza_cumplimiento = models.DateField(blank=True, null=True, verbose_name="Inicio de Vigencia")
    fin_vigencia_poliza_cumplimiento = models.DateField(blank=True, null=True, verbose_name="Fin de Vigencia")
    monto_asegurado_poliza_cumplimiento = models.CharField(max_length=100, blank=True, null=True, choices=MONTO_ASEGURADO_POLIZA_CHOICES, verbose_name="Monto Asegurado")
    valor_monto_asegurado_poliza_cumplimiento = models.DecimalField(max_digits=20, decimal_places=2, blank=True, null=True, verbose_name="Valor del Monto Asegurado")
    valor_asegurado_poliza_cumplimiento = models.CharField(max_length=100, blank=True, null=True, verbose_name="Valor Asegurado")
    inicio_amparo_poliza_cumplimiento = models.DateField(blank=True, null=True, verbose_name="Inicio de Amparo")
    fin_amparo_poliza_cumplimiento = models.DateField(blank=True, null=True, verbose_name="Fin de Amparo")
    expedicion_poliza_cumplimiento = models.DateField(blank=True, null=True, verbose_name="Expedición de Póliza")
    # Campos para la Póliza de RCE
    numero_poliza_rce = models.CharField(max_length=100, blank=True, null=True, verbose_name="Número de Póliza")
    vigencia_amparo_poliza_rce = models.CharField(max_length=100, blank=True, null=True, choices=VIGENCIA_AMPARO_CHOICES, verbose_name="Vigencia de Amparo")
    inicio_vigencia_poliza_rce = models.DateField(blank=True, null=True, verbose_name="Inicio de Vigencia")
    fin_vigencia_poliza_rce = models.DateField(blank=True, null=True, verbose_name="Fin de Vigencia")
    monto_asegurado_poliza_rce = models.CharField(max_length=100, blank=True, null=True, choices=MONTO_ASEGURADO_POLIZA_CHOICES, verbose_name="Monto Asegurado")
    valor_monto_asegurado_poliza_rce = models.DecimalField(max_digits=20, decimal_places=2, blank=True, null=True, verbose_name="Valor del Monto Asegurado")
    valor_asegurado_poliza_rce = models.CharField(max_length=100, blank=True, null=True, verbose_name="Valor Asegurado")
    inicio_amparo_poliza_rce = models.DateField(blank=True, null=True, verbose_name="Inicio de Amparo")
    fin_amparo_poliza_rce = models.DateField(blank=True, null=True, verbose_name="Fin de Amparo")
    expedicion_poliza_rce = models.DateField(blank=True, null=True, verbose_name="Expedición de Póliza")
    tomador = models.CharField(max_length=100, blank=True, null=True, verbose_name="Tomador")
    aseguradora = models.CharField(max_length=100, blank=True, null=True, verbose_name="Aseguradora")
    fecha_radicacion = models.CharField(max_length=100, verbose_name="Fecha de Radicación", blank=True, null=True)
    tipo_fecha_radicacion = models.CharField(max_length=100, choices=TIPO_FECHA_RADICACION_CONTRATO, verbose_name="Tipo de Fecha de Radicación", blank=True, null=True)
    fecha_preliquidacion = models.DateField(blank=True, null=True, verbose_name="Fecha de Preliquidación")
    def clean(self):
        """
        Aplica la regla de negocio: solo puede haber un contrato 'Vigente' 
        por cada Cableoperador.
        """
        if self.estado_contrato == 'Vigente':
            
            # Buscar si YA existe un contrato 'Vigente' para este Cableoperador
            vigente_exists = Contratos.objects.filter(estado_contrato='Vigente', cableoperador=self.cableoperador) # Restringe por Cableoperador
            
            # Excluir la instancia actual (importante para la edición)
            if self.pk:
                vigente_exists = vigente_exists.exclude(pk=self.pk)
            
            if vigente_exists.exists():
                raise ValidationError(
                    {'estado_contrato': 'Este Cableoperador ya tiene un contrato marcado como "Vigente".'}
                )
    class Meta: 
        db_table = "Contratos"
    
    def __str__(self):
        return f"Contrato de {self.cableoperador.nombre} {self.estado_contrato}"