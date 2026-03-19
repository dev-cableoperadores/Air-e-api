from rest_framework import serializers
from .models import UbicacionInspector
from inspectores.serializers import InspectoresSerializer

class UbicacionInspectorSerializer(serializers.ModelSerializer):
    inspector = InspectoresSerializer(read_only=True)
    nombre = serializers.SerializerMethodField()

    class Meta:
        model = UbicacionInspector
        fields = ['id', 'inspector', 'nombre', 'latitud', 'longitud', 'precision', 'timestamp', 'activo']

    def get_nombre(self, obj):
        return obj.inspector.user.get_full_name() or obj.inspector.user.username