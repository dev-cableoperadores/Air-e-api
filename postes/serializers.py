from .models import Postes
from rest_framework import serializers
from cableoperadores.serializers import *
from cableoperadores.models import Cableoperadores

class PostesSerializer(serializers.ModelSerializer):
    total_elementos = serializers.SerializerMethodField()
    # Representación completa en la respuesta
    cableoperador = CableoperadoresSimpleSerializer(read_only=True)
    # Permitir enviar solo el ID del cable-operador al crear/actualizar
    cableoperador_id = serializers.PrimaryKeyRelatedField(
        source='cableoperador',
        queryset=Cableoperadores.objects.all(),
        write_only=True,
        allow_null=True,
    )
    class Meta:
        model = Postes
        fields = '__all__'
        
    def get_total_elementos(self, obj):
        return obj.cantidad_elemento * obj.factor_multiplicador