# importaciones de rest_framework
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated 
from rest_framework.response import Response
from rest_framework import generics, filters, serializers
from rest_framework.pagination import LimitOffsetPagination
from rest_framework import status
from rest_framework.decorators import api_view
# permisos personalizados
from API.permissions import IsGroupMemberForWriteAndDelete
# importaciones de modelos y serializadores
from .models import *
from .serializers import *
# Importaciones para Caching
from django.core.cache import cache # ¡IMPORTANTE para invalidar el caché!

# Tiempo de caché: 15 minutos (900 segundos)
CACHE_TTL = 60 * 15
# Claves de caché (necesarias para invalidación)
CABLEOPERADORES_LIST_CACHE_KEY = 'cableoperadores_list_cache' 

def invalidate_list_cache(key_prefix):
    cache.clear() # Intenta eliminar la clave base si existe

# Paginación personalizada
class CustomLimitOffsetPagination(LimitOffsetPagination):
    default_limit = 50 # Por defecto 5 elementos por página (cambiado de 20)
    #max_limit = 50     # Límite máximo que el cliente puede solicitar
    limit_query_param = 'tamaño' # Cambia el nombre del parámetro de consulta (ej. ?offset=0&tamaño=15)
    offset_query_param = 'desplazamiento'

# Vistas para Cableoperadores
class CableoperadoresList(generics.ListCreateAPIView):
    # Devolver por defecto ordenado alfabéticamente por nombre_largo
    queryset = Cableoperadores.objects.all().order_by('nombre_largo')
    serializer_class = CableoperadoresSerializer
    permission_classes = [IsAuthenticated]
    pagination_class = CustomLimitOffsetPagination
    # Habilita búsqueda por texto en campos relevantes. Usar ?search=texto en la URL.
    filter_backends = [filters.SearchFilter]
    search_fields = [
        'nombre',
        'nombre_largo',
        'ciudad',
        'direccion',
        'NIT',
        'correo',
    ]
    
    def get_cache_key(self, request):
        """Genera una clave de caché única basada en parámetros de paginación y búsqueda"""
        limit = request.query_params.get('tamaño', 50)
        offset = request.query_params.get('desplazamiento', 0)
        search = request.query_params.get('search', '')
        return f"{CABLEOPERADORES_LIST_CACHE_KEY}:limit={limit}:offset={offset}:search={search}"
    
    # 🚨 NUEVO: Sobrescribimos el método 'list' para manejar la caché manualmente
    def list(self, request, *args, **kwargs):
        # 1. Generar una clave de caché única basada en los parámetros
        cache_key = self.get_cache_key(request)
        cached_data = cache.get(cache_key)
        
        if cached_data:
            # print(f"DEBUG: Devolviendo lista desde CACHÉ con clave: {cache_key}")
            # Si encontramos datos en caché, los devolvemos directamente
            return Response(cached_data)
        
        # print(f"DEBUG: Generando lista y guardando en CACHÉ con clave: {cache_key}")
        # 2. Si no hay caché, ejecutamos la lógica normal de ListCreateAPIView
        response = super().list(request, *args, **kwargs)
        
        # 3. Guardar la respuesta (los datos) en la caché antes de devolverla
        # Solo cacheamos si la respuesta fue exitosa
        if response.status_code == 200:
            cache.set(cache_key, response.data, CACHE_TTL)
            
        # 4. Devolver la respuesta generada
        return response
    
    # 🚨 Invalidar caché al crear un nuevo Cableoperador
    def perform_create(self, serializer):
        instance = serializer.save()
        # ¡CORRECTO! Esta llamada es la que borra la caché.
        invalidate_list_cache(CABLEOPERADORES_LIST_CACHE_KEY)
        return instance

class CableoperadoresDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Cableoperadores.objects.all()
    serializer_class = CableoperadoresSerializer
    permission_classes = [IsGroupMemberForWriteAndDelete]

    # 🚨 Invalidar caché al actualizar un Cableoperador
    def perform_update(self, serializer):
        instance = serializer.save()
        # ¡CORRECTO! Esta llamada es la que borra la caché.
        invalidate_list_cache(CABLEOPERADORES_LIST_CACHE_KEY)

    # 🚨 Invalidar caché al eliminar un Cableoperador
    def perform_destroy(self, instance):
        instance.delete()
        # ¡CORRECTO! Esta llamada es la que borra la caché.
        invalidate_list_cache(CABLEOPERADORES_LIST_CACHE_KEY)

# class NotificacionList(generics.ListCreateAPIView):
#     queryset = Notificacion.objects.all()
#     serializer_class = NotificacionSerializer
#     filter_backends = [filters.OrderingFilter, filters.SearchFilter]
#     search_fields = ['cableoperador__nombre']

class NotificacionListByCableoperador(generics.ListCreateAPIView):
    serializer_class = NotificacionSerializer
    pagination_class = CustomLimitOffsetPagination
    def get_queryset(self):
        cableoperador_pk = self.kwargs['cableoperador_pk']
        return Notificacion.objects.filter(cableoperador_id=cableoperador_pk).order_by('-fecha')
  
    def perform_create(self, serializer):
        # 1. Obtener el ID del cableoperador desde la URL (kwargs)
        cableoperador_id = self.kwargs.get('cableoperador_pk')
        # 2. Obtener la instancia del Cableoperador
        try:
            cableoperador_instance = Cableoperadores.objects.get(pk=cableoperador_id)
        except Cableoperadores.DoesNotExist:
            # Manejar si el ID en la URL no existe
            raise serializers.ValidationError(
                {'cableoperador_pk': 'El Cableoperador especificado en la URL no existe.'}
            )
        # 3. Guardar el objeto, forzando la clave foránea con la instancia de la URL.
        serializer.save(cableoperador=cableoperador_instance)

class NotificacionListCreate(generics.ListCreateAPIView):
    queryset = Notificacion.objects.all()
    serializer_class = NotificacionSerializer
    
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        headers = self.get_success_headers(serializer.data)
        
        return Response({
            'success': True,
            'message': 'Notificación creada exitosamente',
            'data': serializer.data
        }, status=status.HTTP_201_CREATED, headers=headers)

class NotificacionDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Notificacion.objects.all()
    serializer_class = NotificacionSerializer
    
    def update(self, request, *args, **kwargs):
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)
        
        return Response({
            'success': True,
            'message': 'Notificación actualizada exitosamente',
            'data': serializer.data
        })

@api_view(['GET'])
def notificacion_stats(request):
    """Endpoint para obtener estadísticas de notificaciones"""
    notificaciones = Notificacion.objects.all()
    
    stats = {
        'total_notificaciones': notificaciones.count(),
        'total_archivos': sum(n.get_total_archivos() for n in notificaciones),
        'por_tipo_notificacion': {},
        'por_cableoperador': {}
    }
    
    # Estadísticas por tipo de notificación
    for tipo, _ in TIPO_NOTIFICACION:
        count = notificaciones.filter(tipo_notificacion=tipo).count()
        if count > 0:
            stats['por_tipo_notificacion'][tipo] = count
    
    # Estadísticas por cableoperador
    for cable in Cableoperadores.objects.all():
        count = notificaciones.filter(cableoperador=cable).count()
        if count > 0:
            stats['por_cableoperador'][cable.nombre] = count
    
    return Response(stats)