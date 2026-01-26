from .models import *
from .serializers import *
from rest_framework import generics, filters
from rest_framework.response import Response
from API.permissions import IsGroupMemberForWriteAndDelete
# Importaciones para Caching
from django.core.cache import cache # ¡IMPORTANTE para invalidar el caché!
# Create your views here.

class IngresoProyectoView(generics.ListCreateAPIView):
    queryset = IngresoProyecto.objects.all().order_by('-fecha_radicacion_prst')
    serializer_class = IngresoProyectoSerializer

class SingleIngresoProyectoView(generics.RetrieveUpdateDestroyAPIView):
    queryset = IngresoProyecto.objects.all()
    serializer_class = IngresoProyectoSerializer

class ProyectosView(generics.ListCreateAPIView):
    queryset = Proyectos.objects.all()
    serializer_class = ProyectosSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = [ 'datos_ingreso__OT_AIRE', 'datos_ingreso__nombre', 'estado_actual', 'estado_inicial', 'datos_ingreso__cableoperador__nombre']
    ordering_fields = ['datos_ingreso__OT_AIRE', 'datos_ingreso__nombre', 'estado_actual', 'estado_inicial', 'datos_ingreso__cableoperador__nombre']
class SingleProyectoView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Proyectos.objects.all()
    serializer_class = ProyectosSerializer

class IngresosNoVinculadosListView(generics.ListAPIView):
    queryset = IngresoProyecto.objects.filter(proyectos__isnull=True)
    serializer_class = IngresoProyectoSerializer
    
class ProyectosInspeccionView(generics.ListCreateAPIView):
    #queryset = ProyectosInspeccion.objects.all()
    serializer_class = ProyectosInspectorSerializer
    def get_queryset(self):
        user = self.request.user
        if user.is_staff == True:
            return ProyectosInspeccion.objects.all().order_by('inspeccionado')
        else:
            return ProyectosInspeccion.objects.filter(brigadas_asignadas__user=user, inspeccionado=False)
        
class SingleProyectosInspeccionView(generics.RetrieveUpdateDestroyAPIView):
    queryset = ProyectosInspeccion.objects.all()
    serializer_class = ProyectosInspectorSerializer
    
class InventarioGeneralView(generics.ListCreateAPIView):
    queryset = InventarioGeneral.objects.all()
    serializer_class = InventarioGeneralSerializer
    search_fields = ['proyecto__id']

class SingleInventarioGeneralView(generics.RetrieveUpdateDestroyAPIView):
    queryset = InventarioGeneral.objects.all()
    serializer_class = InventarioGeneralSerializer

class PrstsInspeccionadosView(generics.ListCreateAPIView):
    queryset = PrstsInspeccionados.objects.all()
    serializer_class = PrstsInspeccionadosSerializers
    
class SinglePrstsInspeccionadosView(generics.RetrieveAPIView):
    queryset = PrstsInspeccionados.objects.all()
    serializer_class = PrstsInspeccionadosSerializers