from .models import *
from .serializers import *
from .models import Notificacion
from rest_framework import generics, filters
from API.permissions import IsGroupMemberForWriteAndDelete
import django_filters
from django_filters.rest_framework import DjangoFilterBackend
# Importaciones para Caching
from django.core.cache import cache # ¡IMPORTANTE para invalidar el caché!
# Agrega estas importaciones al inicio del archivo
from django.core.mail import send_mail
from django.conf import settings as django_settings
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
# Push Notifications
from pywebpush import webpush, WebPushException
from inspectores.models import PushSubscription
import json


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
    serializer_class = ProyectosInspectorSerializer

    def get_queryset(self):
        user = self.request.user
        if user.is_staff:
            return ProyectosInspeccion.objects.all().order_by('inspeccionado', '-fecha_asignacion')
        return ProyectosInspeccion.objects.filter(brigadas_asignadas__user=user, inspeccionado=False)

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        proyecto = serializer.save()
        
        print(f">>> Proyecto creado: {proyecto}")
        print(f">>> Brigadas: {proyecto.brigadas_asignadas.all()}")

        for inspector in proyecto.brigadas_asignadas.all():
            user = inspector.user
            titulo  = f"Nuevo proyecto asignado: {proyecto.nombre}"
            mensaje = (
                f"Hola {user.get_full_name() or user.username},\n\n"
                f"Se te ha asignado el proyecto '{proyecto.nombre}' "
                f"(KMZ: {proyecto.kmzimport.filename}).\n\n"
                f"Ingresa a la aplicación para ver los detalles."
            )
            Notificacion.objects.create(usuario=user, titulo=titulo, mensaje=mensaje, proyecto=proyecto)

            if user.email:
                try:
                    send_mail(
                        subject=titulo,
                        message=mensaje,
                        from_email=django_settings.DEFAULT_FROM_EMAIL,
                        recipient_list=[user.email],
                        fail_silently=True,
                    )
                except Exception:
                    pass

            # Push notification al navegador del inspector
            subscriptions = PushSubscription.objects.filter(user=user)
            for sub in subscriptions:
                try:
                    webpush(
                        subscription_info={
                            "endpoint": sub.endpoint,
                            "keys": {"p256dh": sub.p256dh, "auth": sub.auth}
                        },
                        data=json.dumps({
                            "title": "📋 Nueva Asignación",
                            "body": f"Se te asignó el proyecto: {proyecto.nombre}",
                            "url": "/inspecciones/asignacion"
                        }),
                        vapid_private_key=django_settings.VAPID_PRIVATE_KEY,
                        vapid_claims={"sub": "mailto:admin@aire.com"}
                    )
                except WebPushException as e:
                    if e.response and e.response.status_code == 410:
                        sub.delete()  # Subscription expirada
                except Exception:
                    pass

        headers = self.get_success_headers(serializer.data)
        return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)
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

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def mis_notificaciones(request):
    notifs = Notificacion.objects.filter(usuario=request.user)
    serializer = NotificacionSerializer(notifs, many=True)
    return Response(serializer.data)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def marcar_leidas(request):
    Notificacion.objects.filter(usuario=request.user, leida=False).update(leida=True)
    return Response({'ok': True})