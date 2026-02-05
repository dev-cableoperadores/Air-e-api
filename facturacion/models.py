from django.db import models
from cableoperadores.models import Cableoperadores
from django.utils import timezone
# Create your models here.
class Facturacion(models.Model):
    cableoperador = models.ForeignKey(Cableoperadores, on_delete=models.CASCADE, default=1)
    Mes_uso = models.DateField(verbose_name='Mes de Uso')
    Fecha_facturacion = models.DateField(verbose_name='Fecha de Facturación')
    Num_factura = models.CharField(max_length=50, verbose_name='Número de Factura')
    Valor_facturado_iva = models.DecimalField(max_digits=50,decimal_places=2, verbose_name='Valor IVA')
    Valor_iva_millones = models.FloatField(verbose_name='Valor en millones')
    Fecha_vencimiento = models.DateField(verbose_name='Fecha de Vencimiento')
    Periodo_vencimiento = models.DateField(verbose_name='Periodo de Vencimiento')
    # Estado de la Factura
    ESTADO_CHOICES = [
        ('Pendiente', 'Pendiente'),
        ('PagadaParcial', 'Pago Parcial'),
        ('Pagada', 'Pagada'),
        ('Anulada', 'Anulada'),
        ('Acuerdo de pago', 'Acuerdo de pago'),
    ]
    estado = models.CharField(
        max_length=20,
        choices=ESTADO_CHOICES,
        default='Pendiente',
        verbose_name='Estado de Pago'
    )
    Factura_aceptada = models.BooleanField(default=True, verbose_name='Factura Aceptada')
    Factura_CRC = models.BooleanField(default=False, verbose_name='Factura CRC')
    acuerdo_pago = models.BooleanField(default=False, verbose_name='Acuerdo de Pago')
    esta_vencida = models.BooleanField(default=False, verbose_name='¿Está vencida?')

    def save(self, *args, **kwargs):
        # Lógica manual: Comparar antes de guardar
        if self.Fecha_vencimiento < timezone.now().date():
            self.esta_vencida = True
        else:
            self.esta_vencida = False
            
        super(Facturacion, self).save(*args, **kwargs)
    
    def __str__(self):
        return f"Factura {self.Num_factura} - {self.cableoperador.nombre} - {self.pk}"
    class Meta:
        db_table = 'Facturacion'
        
class registro_pago(models.Model):
    facturacion = models.ForeignKey(Facturacion, related_name='pagos', on_delete=models.CASCADE)
    fecha_pago = models.DateField(verbose_name='Fecha pago')
    periodo_pago = models.DateField(verbose_name='Periodo pago')
    monto_pagado = models.DecimalField(max_digits=20, decimal_places=2)
    observaciones = models.TextField(blank=True, null=True)
    fecha_aplicacion = models.DateField(max_length=50, verbose_name='Fecha de aplicacion', blank=True, null=True)
    fecha_confirmacion = models.DateField(blank=True, null=True, verbose_name='Fecha de confirmacion')
    fecha_indicador_recaudo = models.DateField(blank=True, null=True, verbose_name='Fecha indicador de recaudo')
    fecha_pago_indicador_recaudo = models.DateField(blank=True, null=True, verbose_name='Fecha pago indicador de recaudo')
    factura_interes = models.BooleanField(default=False, verbose_name='Factura interés', blank=True, null=True)
    interes_gravado_iva = models.BooleanField(default=False, verbose_name='Interés gravado IVA', blank=True, null=True)

    def __str__(self):
        return f"Registro de pago para {self.facturacion.Num_factura} - {self.fecha_pago}"

    class Meta:
        db_table = 'Registro_pago'
        
# class registro_acuerdo_pago(models.Model):
#     facturacion = models.ForeignKey(Facturacion, on_delete=models.CASCADE)
#     fecha_acuerdo = models.DateField(verbose_name='Fecha de Acuerdo')
#     monto_acuerdo = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Monto del Acuerdo')
#     fecha_pago_acuerdo = models.DateField(verbose_name='Fecha de Pago del Acuerdo', null=True, blank=True)
#     observaciones = models.TextField(blank=True, null=True)

#     def __str__(self):
#         return f"Acuerdo de pago para {self.facturacion.Num_factura} - {self.fecha_acuerdo}"

#     class Meta:
#         db_table = 'Registro_acuerdo_pago'

class Acuerdo_pago(models.Model):
    facturacion = models.ForeignKey(Facturacion, related_name='acuerdos', on_delete=models.CASCADE)
    fecha_acuerdo = models.DateField(verbose_name='Fecha de Acuerdo')
    monto_acuerdo = models.DecimalField(max_digits=20, decimal_places=2, verbose_name='Monto del Acuerdo')
    fecha_pago_acuerdo = models.DateField(verbose_name='Fecha de Pago del Acuerdo', null=True, blank=True)
    numero_cuotas = models.IntegerField(verbose_name='Número de Cuotas', default=1)
    observaciones = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"Acuerdo de pago para {self.facturacion.Num_factura} - {self.fecha_acuerdo}"

    class Meta:
        db_table = 'Acuerdo_pago'