from rest_framework import serializers
from .models import *
from cableoperadores.serializers import *

# Serializer para el modelo inspector
class InspectoresSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    class Meta:
        model = Inspectores
        fields = '__all__'
        
# Serializadores para los modelos relacionados con la importación de archivos KMZ, incluyendo GeoFeature y GeoPoint.
class GeoPointSerializer(serializers.ModelSerializer):
    class Meta:
        model = GeoPoint
        fields = ['latitude', 'longitude', 'altitude', 'order']

class GeoFeatureSerializer(serializers.ModelSerializer):
    points = GeoPointSerializer(many=True, read_only=True)
    
    class Meta:
        model = GeoFeature
        fields = ['id', 'feature_type', 'name', 'description', 'points', 'created_at']

class KMZImportSerializer(serializers.ModelSerializer):
    features = GeoFeatureSerializer(many=True, read_only=True)
    features_type_point = serializers.SerializerMethodField(read_only=True)
    class Meta:
        model = KMZImport
        fields = ['id', 'filename', 'uploaded_at', 'features_count', 'features', 'features_type_point']
        
    # se filtro por el name GeoFeature, si el name se puede convertir en entero se envia si no no se envia
    def to_representation(self, instance):
        representation = super().to_representation(instance)
        filtered_features = []
        for feature in representation['features']:
            try:
                if feature['feature_type'] == 'linestring' or '[POSTE]' in feature['name']:
                    feature['name'] = feature['name'].replace('[POSTE] ', '')
                    filtered_features.append(feature)
            except ValueError:
                continue
        representation['features'] = filtered_features
        return representation
    def get_features_type_point(self, obj):
        count = 0
        features = obj.features.all() 
        
        for feature in features:
            try:
                if feature.feature_type == 'point' and '[POSTE]' in feature.name:
                    count += 1
            except (ValueError, AttributeError):
                continue
                
        return count
        