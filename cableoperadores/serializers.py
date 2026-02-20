from rest_framework import serializers
from .models import *
from django.contrib.auth.models import User, Group

# Serializer para el modelo User
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name']

# Serializer para el modelo Cableoperadores
class CableoperadoresSerializer(serializers.ModelSerializer):
    ejecutiva = UserSerializer(read_only=True)
    ejecutiva_id = serializers.PrimaryKeyRelatedField(
        source='ejecutiva',
        queryset=User.objects.all(),
        write_only=True
    )
    class Meta:
        model = Cableoperadores
        fields = '__all__'

# Serializer para el modelo Cableoperadores con campos limitados
class CableoperadoresSimpleSerializer(serializers.ModelSerializer):
    ejecutiva = UserSerializer(read_only=True)
    class Meta:
        model = Cableoperadores
        fields = ['id', 'nombre', 'nombre_largo', 'ejecutiva']

# Serializer para el modelo Group
class GroupSerializer(serializers.ModelSerializer):
    class Meta:
        model = Group
        fields = ['id', 'name']
        
# Serializer para el modelo Notificacion
class NotificacionSerializer(serializers.ModelSerializer):
    cableoperador = CableoperadoresSimpleSerializer(read_only=True)
    cableoperador_id = serializers.PrimaryKeyRelatedField(queryset=Cableoperadores.objects.all(), write_only=True, source='cableoperador')
    class Meta:
        model = Notificacion
        fields = ['id', 'tipo_notificacion', 'fecha', 'cableoperador', 'cableoperador_id']