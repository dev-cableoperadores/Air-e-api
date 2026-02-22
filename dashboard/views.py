from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from cableoperadores.models import Cableoperadores
from contratos.models import Contratos
from facturacion.models import Facturacion
from django.core.cache import cache

# Time-to-live de caché en segundos (15 minutos)
CACHE_TTL = 60 * 15
# Clave para el resumen del dashboard
DASHBOARD_CACHE_KEY = 'dashboard_summary_cache'


class DashoardView(APIView):
    def get(self, request):
        # Intentar devolver desde caché
        cached = cache.get(DASHBOARD_CACHE_KEY)
        if cached is not None:
            return Response(cached, status=status.HTTP_200_OK)

        # Obtener el total de cableoperadores
        total_cableoperadores = Cableoperadores.objects.count()

        # Obtener el total de contratos
        total_contratos = Contratos.objects.count()
        contratos_activos = Contratos.objects.filter(estado_contrato='Vigente').count()
        contratos_vencidos = Contratos.objects.filter(estado_contrato='Vencido').count()
        # Obtener el total de facturas
        total_facturas = Facturacion.objects.count()
        facturas_pendientes = Facturacion.objects.filter(estado='Pendiente').count()

        # Construir la respuesta con los datos obtenidos
        data = {
            'total_cableoperadores': total_cableoperadores,
            'total_contratos': total_contratos,
            'contratos_activos': contratos_activos,
            'facturas_pendientes': facturas_pendientes,
            'contratos_vencidos': contratos_vencidos,
            'total_facturas': total_facturas,
        }

        # Guardar en caché antes de devolver
        cache.set(DASHBOARD_CACHE_KEY, data, CACHE_TTL)

        return Response(data, status=status.HTTP_200_OK)