from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from django.utils import timezone
from datetime import timedelta

from .models import UbicacionInspector
from .serializers import UbicacionInspectorSerializer
from inspectores.models import Inspectores


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def enviar_ubicacion(request):
    """El inspector envía su ubicación actual"""
    try:
        inspector = Inspectores.objects.get(user=request.user)
    except Inspectores.DoesNotExist:
        return Response({'error': 'Usuario no es inspector'}, status=status.HTTP_403_FORBIDDEN)

    latitud = request.data.get('latitud')
    longitud = request.data.get('longitud')
    precision = request.data.get('precision', 0)

    if not latitud or not longitud:
        return Response({'error': 'Latitud y longitud requeridas'}, status=status.HTTP_400_BAD_REQUEST)

    ubicacion, created = UbicacionInspector.objects.update_or_create(
        inspector=inspector,
        defaults={
            'latitud': latitud,
            'longitud': longitud,
            'precision': precision,
            'activo': True,
        }
    )
    return Response({'ok': True, 'created': created})


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def desactivar_ubicacion(request):
    """El inspector desactiva su rastreo"""
    try:
        inspector = Inspectores.objects.get(user=request.user)
        UbicacionInspector.objects.filter(inspector=inspector).update(activo=False)
        return Response({'ok': True})
    except Inspectores.DoesNotExist:
        return Response({'error': 'Usuario no es inspector'}, status=status.HTTP_403_FORBIDDEN)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def ubicaciones_activas(request):
    """El admin ve todas las ubicaciones activas (últimos 5 minutos)"""
    if not request.user.is_staff:
        return Response({'error': 'No autorizado'}, status=status.HTTP_403_FORBIDDEN)

    hace_5_min = timezone.now() - timedelta(minutes=5)
    ubicaciones = UbicacionInspector.objects.filter(
        activo=True,
        timestamp__gte=hace_5_min
    ).select_related('inspector__user')

    serializer = UbicacionInspectorSerializer(ubicaciones, many=True)
    return Response(serializer.data)