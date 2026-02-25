from .models import *
from .serializers import *
from rest_framework import generics, status
from API.permissions import IsGroupMemberForWriteAndDelete
from rest_framework.response import Response
from django.db import transaction
from rest_framework.permissions import IsAuthenticated
from django.db.models import Q

# Vistas para listar y crear inspectores
class InspectoresView(generics.ListCreateAPIView):
    queryset = Inspectores.objects.all()
    serializer_class = InspectoresSerializer
    permission_classes = [IsGroupMemberForWriteAndDelete]

# Vistas para obtener, actualizar y eliminar un inspector por user_id (el FK hacia auth.User)

class SingleInspectoresView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Inspectores.objects.all()
    serializer_class = InspectoresSerializer
    permission_classes = [IsGroupMemberForWriteAndDelete]
    # use the related user id instead of the default pk field so the URL
    # pattern can be defined with `<int:user_id>/` and the view will
    # perform the lookup against the foreign key column that Django
    # automatically creates (``user_id``).
    lookup_field = 'user_id'
    lookup_url_kwarg = 'user_id'
    
# Vistas para manejar la importación de archivos KMZ, incluyendo listar y crear
class KMZImportListCreateView(generics.ListCreateAPIView):
    """
    Vista para listar importaciones y procesar la subida de nuevos datos KMZ.
    """
    queryset = KMZImport.objects.all().order_by('-uploaded_at')
    serializer_class = KMZImportSerializer
    permission_classes = [IsAuthenticated]

    def create(self, request, *args, **kwargs):
        """
        Sobrescribimos el método create para manejar la lógica personalizada
        de procesamiento de features y puntos.
        """
        filename = request.data.get('filename')
        features = request.data.get('features', [])

        if not filename or not features:
            return Response(
                {'error': 'Faltan datos requeridos: filename o features'},
                status=status.HTTP_400_BAD_REQUEST
            )
        # Aquí podríamos agregar validaciones adicionales sobre el formato de los features, tipos, etc. Si algo no es correcto, podemos devolver un error 400 con detalles.
        try:
            with transaction.atomic():
                # 1. Crear el registro principal
                kmz_import = KMZImport.objects.create(
                    filename=filename,
                    features_count=len(features)
                )

                # 2. Procesar la lógica de negocio (Features y Puntos)
                self._process_features(kmz_import, features)

                # 3. Serializar y responder (usando el comportamiento estándar de DRF)
                serializer = self.get_serializer(kmz_import)
                headers = self.get_success_headers(serializer.data)
                return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)

        except Exception as e:
            return Response(
                {'error': str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

    def _process_features(self, kmz_import, features):
        """
        Método auxiliar para organizar la creación de geometrías.
        """
        type_map = {
            'point': 'point',
            'linestring': 'linestring',
            'polygon': 'polygon',
            'poste': 'point'
        }

        for feature_data in features:
            feature_type = feature_data.get('type', '').lower()
            db_type = type_map.get(feature_type)
            
            if not db_type:
                continue
            final_name = feature_data.get('name', '')
            if feature_type == 'poste':
                # Le agregamos un prefijo único. Ej: "P1" se convierte en "[POSTE] P1"
                final_name = f"[POSTE] {final_name}"
            geo_feature = GeoFeature.objects.create(
                kmz_import=kmz_import,
                feature_type=db_type,
                name=final_name,
                description=feature_data.get('description', '')
            )

            coordinates = feature_data.get('coordinates')
            
            # Manejo de coordenadas
            if feature_type in ['point', 'poste']:
                self._create_point(geo_feature, coordinates, 0)
            else:
                for index, coord in enumerate(coordinates):
                    self._create_point(geo_feature, coord, index)

    def _create_point(self, feature, coord_data, order):
        """Crea una instancia de GeoPoint"""
        GeoPoint.objects.create(
            feature=feature,
            latitude=coord_data['lat'],
            longitude=coord_data['lon'],
            altitude=coord_data.get('alt', 0),
            order=order
        )
        
class KMZImportDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    Vista para ver, actualizar o eliminar una importación de KMZ específica.
    """
    queryset = KMZImport.objects.all()
    serializer_class = KMZImportSerializer
    permission_classes = [IsAuthenticated] # O IsGroupMemberForWriteAndDelete si prefieres

# kmzimport no han sido vinculados a proyectos de inspección
class KMZImportNOVinculados(generics.ListCreateAPIView):
    queryset = KMZImport.objects.all().order_by('-uploaded_at').filter(proyectosinspeccion__isnull=True)
    serializer_class = KMZImportSerializer
    permission_classes = [IsAuthenticated]
    
# kmzimport que no hayan terminado la inspeccion
class KMZImportInspeccionadosView(generics.ListCreateAPIView):
    queryset = KMZImport.objects.all().order_by('-uploaded_at').filter(Q(proyectosinspeccion__inspeccionado=False) | Q(proyectosinspeccion__isnull=True))
    serializer_class = KMZImportSerializer
    permission_classes = [IsAuthenticated]