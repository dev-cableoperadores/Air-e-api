from django.shortcuts import render
# Importa tu modelo donde guardas el JSON
# from .models import TuModelo 

import pandas as pd
from io import BytesIO
from django.http import HttpResponse
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
# Importa tus modelos y serializadores reales
from inspectores.models import KMZImport
from inspectores.serializers import KMZImportSerializer

class ExportarGPSExcelView(APIView):
    """
    Endpoint para convertir los datos filtrados de un KMZImport en un Excel.
    Usa la lógica del serializador para filtrar postes y linestrings.
    """
    def get(self, request, pk):
        try:
            # 1. Obtener el objeto de la base de datos o 404
            objeto = get_object_or_404(KMZImport, pk=pk)
            
            # --- INTEGRACIÓN CON TU SERIALIZADOR ---
            # Usamos el serializador para obtener los datos ya filtrados por tu lógica de 'to_representation'
            serializer = KMZImportSerializer(objeto)
            datos_json = serializer.data.get('features', [])
            
            # Mock de datos para que el archivo sea funcional de inmediato
            # datos_json = [
            #     {
            #         "id": 1117,
            #         "feature_type": "point",
            #         "name": "1",
            #         "description": "",
            #         "points": [{"latitude": 11.24, "longitude": -74.20, "altitude": 0.0}],
            #         "created_at": "2026-02-05T15:12:39Z"
            #     }
            # ]
            
            # 2. Procesar los datos (Aplanado manual limpio)
            filas = []
            for feature in datos_json:
                base_info = {
                    "feature_id": feature.get("id"),
                    "name": feature.get("name"),
                    "type": feature.get("feature_type"),
                    "description": feature.get("description"),
                    "created_at": feature.get("created_at")
                }
                
                # Extraer puntos (soporta puntos únicos o trayectorias)
                for pt in feature.get("points", []):
                    nueva_fila = base_info.copy()
                    nueva_fila.update({
                        "latitude": pt.get("latitude"),
                        "longitude": pt.get("longitude"),
                        "altitude": pt.get("altitude"),
                        "order": pt.get("order")
                    })
                    filas.append(nueva_fila)

            # 3. Crear el DataFrame de Pandas
            if not filas:
                return Response({"error": "No hay datos que coincidan con los filtros para exportar."}, status=status.HTTP_404_NOT_FOUND)
                
            df = pd.DataFrame(filas)

            # 4. Crear el archivo Excel en memoria
            output = BytesIO()
            with pd.ExcelWriter(output, engine='openpyxl') as writer:
                df.to_excel(writer, index=False, sheet_name='Datos GPS Filtrados')
            
            output.seek(0)

            # 5. Configurar la respuesta HTTP para descarga
            response = HttpResponse(
                output.getvalue(),
                content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
            )
            response['Content-Disposition'] = f'attachment; filename="inspeccion_{objeto}.xlsx"'
            
            return response

        except Exception as e:
            return Response(
                {"error": f"Error al generar Excel: {str(e)}"}, 
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
            
# Create your views here.
