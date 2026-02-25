from .models import *
from .serializers import *
from rest_framework import generics, filters
from API.permissions import IsGroupMemberForWriteAndDelete
import django_filters
from django_filters.rest_framework import DjangoFilterBackend
# Importaciones para Caching
from django.core.cache import cache # ¡IMPORTANTE para invalidar el caché!

# Create your views here.
# Vista para listar y crear ingresos de proyectos
class IngresoProyectoView(generics.ListCreateAPIView):
    queryset = IngresoProyecto.objects.all().order_by('-fecha_radicacion_prst')
    serializer_class = IngresoProyectoSerializer

# Vista para obtener, actualizar o eliminar un ingreso de proyecto específico por su ID
class SingleIngresoProyectoView(generics.RetrieveUpdateDestroyAPIView):
    queryset = IngresoProyecto.objects.all()
    serializer_class = IngresoProyectoSerializer

# Vista para listar proyectos, obtener detalles de un proyecto específico por su ID, y otras operaciones relacionadas con proyectos
class ProyectosView(generics.ListCreateAPIView):
    queryset = Proyectos.objects.all()
    serializer_class = ProyectosSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = [ 'datos_ingreso__OT_AIRE', 'datos_ingreso__nombre', 'estado_actual', 'estado_inicial', 'datos_ingreso__cableoperador__nombre']
    ordering_fields = ['datos_ingreso__OT_AIRE', 'datos_ingreso__nombre', 'estado_actual', 'estado_inicial', 'datos_ingreso__cableoperador__nombre']

# Vista para obtener, actualizar o eliminar un proyecto específico por su ID
class SingleProyectoView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Proyectos.objects.all()
    serializer_class = ProyectosSerializer

# Vista para listar ingresos de proyectos que no están vinculados a ningún proyecto
class IngresosNoVinculadosListView(generics.ListAPIView):
    queryset = IngresoProyecto.objects.filter(proyectos__isnull=True)
    serializer_class = IngresoProyectoSerializer
    
# Vista para asignar proyectos a inspectores
class ProyectosInspeccionView(generics.ListCreateAPIView):
    #queryset = ProyectosInspeccion.objects.all()
    serializer_class = ProyectosInspectorSerializer
    def get_queryset(self):
        user = self.request.user
        if user.is_staff == True:
            return ProyectosInspeccion.objects.all().order_by('inspeccionado', '-fecha_asignacion')
        else:
            return ProyectosInspeccion.objects.filter(brigadas_asignadas__user=user, inspeccionado=False)

# Vista para obtener, actualizar o eliminar una asignación de proyecto a inspector específico por su ID     
class SingleProyectosInspeccionView(generics.RetrieveUpdateDestroyAPIView):
    queryset = ProyectosInspeccion.objects.all()
    serializer_class = ProyectosInspectorSerializer
    
# Vista para listar y crear inventarios generales
class InventarioGeneralView(generics.ListCreateAPIView):
    queryset = InventarioGeneral.objects.all()
    serializer_class = InventarioGeneralSerializer
    search_fields = ['proyecto__id']

# Vista para obtener, actualizar o eliminar un inventario general específico por su ID
class SingleInventarioGeneralView(generics.RetrieveUpdateDestroyAPIView):
    queryset = InventarioGeneral.objects.all()
    serializer_class = InventarioGeneralSerializer

# Foltro para PrstsInspeccionados basado en el campo 'inventario' que es una clave foránea a InventarioGeneral
class FilterPrst(django_filters.FilterSet):
    inventario = django_filters.NumberFilter(
        field_name='inventario__id',
        lookup_expr='exact'
    )
    class Meta:
        model = PrstsInspeccionados
        fields = ['inventario']

# Vista para listar y crear registros de postes inspeccionados
class PrstsInspeccionadosView(generics.ListCreateAPIView):
    queryset = PrstsInspeccionados.objects.all()
    serializer_class = PrstsInspeccionadosSerializers
    search_fields =['inventario__id']
    filter_backends = [
        DjangoFilterBackend,      # Para filtros exactos (estado_contrato, cableoperador)
        filters.SearchFilter,      # Para búsqueda por texto (search)
        filters.OrderingFilter     # Para ordenamiento
    ]
    filterset_class = FilterPrst

# Vista para obtener, actualizar o eliminar un registro de poste inspeccionado específico por su ID
class SinglePrstsInspeccionadosView(generics.RetrieveUpdateDestroyAPIView):
    queryset = PrstsInspeccionados.objects.all()
    serializer_class = PrstsInspeccionadosSerializers
    