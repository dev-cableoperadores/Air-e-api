from django.core.management.base import BaseCommand
from django.db import transaction
from django.db.models import Sum
from decimal import Decimal, ROUND_HALF_UP
from facturacion.models import Facturacion, registro_pago

class Command(BaseCommand):
    help = 'Actualiza el estado de las facturas basado en el monto pagado'

    def handle(self, *args, **kwargs):
        self.stdout.write("Iniciando actualización masiva de estados...")
        
        # Lista para acumular objetos que realmente necesitan cambio
        facturas_a_actualizar = []
        contador_cambios = 0
        
        # Usamos iterator para no saturar la memoria RAM
        queryset = Facturacion.objects.all().iterator(chunk_size=1000)

        for factura in queryset:
            # --- Cálculo del monto pagado (replicando la lógica del serializer) ---
            total_pagos = factura.pagos.aggregate(Sum('monto_pagado'))['monto_pagado__sum'] or Decimal('0.00')
            
            # Asegurar que es Decimal
            if isinstance(total_pagos, float):
                monto_pagado = Decimal(str(total_pagos))
            else:
                monto_pagado = total_pagos
            
            # Redondear a 2 decimales
            monto_pagado = monto_pagado.quantize(
                Decimal('0.00'), rounding=ROUND_HALF_UP
            )
            
            # Convertir valor_facturado a Decimal
            valor_facturado = Decimal(str(factura.Valor_facturado_iva)).quantize(
                Decimal('0.00'), rounding=ROUND_HALF_UP
            )

            # --- Lógica de determinación del estado ---
            nuevo_estado = factura.estado

            if monto_pagado == 0:
                nuevo_estado = 'Pendiente'
            elif monto_pagado >= valor_facturado:
                nuevo_estado = 'Pagada'
            elif 0 < monto_pagado < valor_facturado:
                nuevo_estado = 'PagadaParcial'

            # --- Verificación de cambio ---
            if factura.estado != nuevo_estado:
                factura.estado = nuevo_estado
                facturas_a_actualizar.append(factura)
                contador_cambios += 1

            # --- Guardado por lotes (Batch) ---
            if len(facturas_a_actualizar) >= 1000:
                self.guardar_lote(facturas_a_actualizar)
                facturas_a_actualizar = []

        # Guardar los últimos registros
        if facturas_a_actualizar:
            self.guardar_lote(facturas_a_actualizar)

        self.stdout.write(self.style.SUCCESS(
            f'¡Proceso completado exitosamente! Se actualizaron {contador_cambios} facturas.'
        ))

    def guardar_lote(self, lista_objetos):
        """Ejecuta una sola consulta SQL para actualizar todo el lote"""
        cantidad = len(lista_objetos)
        Facturacion.objects.bulk_update(lista_objetos, ['estado'], batch_size=1000)
        self.stdout.write(f"Actualizados {cantidad} registros...")