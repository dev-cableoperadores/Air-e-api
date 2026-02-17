from rest_framework import serializers
from .models import *
from cableoperadores.serializers import *
from django.db.models import Sum
from decimal import Decimal, ROUND_HALF_UP
from django.utils import timezone

# Serializer para registro de pagos relacionados con la facturación
class RegistroPagoSerializer(serializers.ModelSerializer):
    class Meta:
        model = registro_pago
        fields = '__all__'

# Serializer para la factura, incluyendo campos calculados para el monto pagado, monto pendiente, estado y vencimiento.
class FacturaSerializer(serializers.ModelSerializer):
    # Campo que calcula la suma de pagos (solo lectura)
    monto_pagado = serializers.SerializerMethodField()
    estado = serializers.SerializerMethodField()
    esta_vencida = serializers.SerializerMethodField()
    #cableoperador = serializers.CharField(source='contratos.cableoperador.nombre', read_only=True)
    # Representación completa en la respuesta
    cableoperador = CableoperadoresSimpleSerializer(read_only=True)
    # Permitir enviar solo el ID del cable-operador al crear/actualizar
    cableoperador_id = serializers.PrimaryKeyRelatedField(
        source='cableoperador',
        queryset=Cableoperadores.objects.all(),
        write_only=True,
        required=False,
        allow_null=True,
    )
    # Mostrar todos los registros de pago anidados
    pagos = RegistroPagoSerializer(many=True, read_only=True) 
    monto_pendiente = serializers.SerializerMethodField()
    class Meta:
        model = Facturacion
        fields = '__all__'

    # Calcular el monto pagado
    def get_monto_pagado(self, obj):
        total = obj.pagos.aggregate(Sum('monto_pagado'))['monto_pagado__sum'] or Decimal('0.00')
        # Asegurar Decimal si viene como float
        if isinstance(total, float):
            total = Decimal(str(total))
        return float(round(total, 2))

    # Calcular el monto pendiente
    def get_monto_pendiente(self, obj):
        total_pagos = obj.pagos.aggregate(Sum('monto_pagado'))['monto_pagado__sum'] or Decimal('0.00')
        if isinstance(total_pagos, float):
            total_pagos = Decimal(str(total_pagos))
        # Convertir el valor facturado (float) a Decimal para la operación
        valor_facturado = obj.Valor_facturado_iva
        valor_facturado_dec = Decimal(str(valor_facturado)) if valor_facturado is not None else Decimal('0.00')
        pendiente = valor_facturado_dec - total_pagos
        return float(round(pendiente, 2))

    # Calcular el estado de la factura
    def get_estado(self, obj):
        # 1. Aseguramos que ambos sean floats con el mismo redondeo
        monto_pagado = Decimal(str(self.get_monto_pagado(obj))).quantize(Decimal('0.00'), rounding=ROUND_HALF_UP)
        valor_facturado = Decimal(str(obj.Valor_facturado_iva)).quantize(Decimal('0.00'), rounding=ROUND_HALF_UP)
        
        nuevo_estado = obj.estado
        hubo_cambio = False

        # 2. Lógica de comparación
        if monto_pagado == 0:
            if obj.estado != 'Pendiente':
                nuevo_estado = 'Pendiente'
                hubo_cambio = True
                
        # Aquí estaba el problema: usamos >= con el mismo tipo de dato
        elif monto_pagado >= valor_facturado:
            if obj.estado != 'Pagada':
                nuevo_estado = 'Pagada'
                hubo_cambio = True
                
        elif 0 < monto_pagado < valor_facturado:
            if obj.estado != 'PagadaParcial':
                nuevo_estado = 'PagadaParcial'
                hubo_cambio = True

        # 3. Guardado
        if hubo_cambio:
            obj.estado = nuevo_estado
            obj.save(update_fields=['estado']) # update_fields es más seguro y rápido
            print(f"Factura {obj.Num_factura} actualizada a {nuevo_estado}")
        
        return nuevo_estado # Retornamos el nuevo estado directamente  # Retorna el estado original si no coincide con ninguna condición
    
    # Calcular si la factura está vencida
    def get_esta_vencida(self, obj):
        fecha_actual = timezone.now().date()
        
        # 1. Determinar el estado lógico actual
        # Si la fecha de vencimiento es menor a hoy, debería estar vencida (True)
        deberia_estar_vencida = obj.Fecha_vencimiento < fecha_actual

        # 2. Verificar si el estado en la base de datos es diferente al lógico
        if obj.esta_vencida != deberia_estar_vencida:
            obj.esta_vencida = deberia_estar_vencida
            # update_fields es clave para no sobreescribir otros campos por error
            obj.save(update_fields=['esta_vencida']) 
            print(f'Factura {obj} actualizada: {obj.esta_vencida}')

        return obj.esta_vencida

# Serializer para acuerdos de pago relacionados con la facturación
class AcuerdoPagoSerializers(serializers.ModelSerializer):
    class Meta:
        model = Acuerdo_pago
        fields = '__all__'
        
    # se marca como true el campo de acuerdo_pago en la factura asociada
    def create(self, validated_data):
        acuerdo = super().create(validated_data)
        factura = acuerdo.facturacion
        factura.acuerdo_pago = True

        factura.save()
        return acuerdo
    def update(self, instance, validated_data):
        acuerdo = super().update(instance, validated_data)
        factura = acuerdo.facturacion
        factura.acuerdo_pago = True

        factura.save()
        return acuerdo


            