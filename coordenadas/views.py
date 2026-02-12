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
from django.utils import timezone
# Importa tus modelos y serializadores reales
from inspectores.models import KMZImport
from proyectos.models import InventarioGeneral, PrstsInspeccionados, ProyectosInspeccion
from inspectores.serializers import KMZImportSerializer
from proyectos.serializers import InventarioGeneralSerializer, PrstsInspeccionadosSerializers, ProyectosInspectorSerializer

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
class ExportarInventarioGeneralExcel(APIView):
    def get(self, request, pk):
        # NOTA: Ahora 'pk' se asume que es el ID del PROYECTO, no del inventario individual
        try:
            # 1. Buscamos todos los registros de inventario de ese proyecto
            # CAMBIO IMPORTANTE: Usamos .filter() en lugar de get_object_or_404
            inventarios = InventarioGeneral.objects.filter(proyecto_id=pk)
            proyecto = ProyectosInspeccion.objects.filter(pk=pk).first()
            nombre_proyecto = proyecto.nombre
            if not inventarios.exists():
                 return Response({"error": "No se encontraron inventarios para este proyecto"}, status=404)

            lista_final_para_excel = [] # Aquí guardaremos todas las filas (postes)

            # 2. Bucle Principal: Recorremos cada poste del proyecto
            for inventario in inventarios:
                
                # Serializamos el poste actual
                serializer = InventarioGeneralSerializer(inventario).data
                
                # Obtenemos los PRSTs SOLO de este poste
                prsts_query = PrstsInspeccionados.objects.filter(inventario=inventario)

                # 3. Creamos el diccionario base (Datos del Poste)
                fila_poste = {
                    'Fecha': serializer.get('fecha'),
                    # Aseguramos acceso seguro a datos anidados
                    'Brigada': serializer.get('brigada_responsable', {}).get('user', {}).get('username', 'N/A'),
                    'N° Poste en plano': serializer.get('numero_poste_en_plano'),
                    'Coordenadas': serializer.get('coordenada'),
                    'Elementos existentes': serializer.get('elementos_existentes'),
                    'Tipo Poste': serializer.get('tipo_poste'),
                    'Material': serializer.get('material'),
                    'Altura': serializer.get('altura'),
                    'RF1_Poste': serializer.get('rf1'),
                    'RF2_Poste': serializer.get('rf2'), # Corregido (antes tenías RF1 repetido)
                    'RF3_Poste': serializer.get('rf3'),
                    'Cantidad PRST': serializer.get('cantidad_prst', 0),
                    'Observaciones': serializer.get('observaciones'),
                }

                # 4. Bucle Interno: Agregamos las columnas dinámicas de los PRSTs
                if prsts_query.exists():
                    for i, prst in enumerate(prsts_query, start=1):
                        fila_poste[f'Cableoperador {i}'] = str(prst.cableoperador.nombre) if prst.cableoperador else 'N/A'
                        fila_poste[f'Cable {i}'] = prst.cable if prst.cable else 0
                        fila_poste[f'Caja empalme {i}'] = prst.caja_empalme if prst.caja_empalme else 0
                        fila_poste[f'Reserva {i}'] = prst.reserva if prst.reserva else 0
                        fila_poste[f'Nap {i}'] = prst.nap if prst.nap else 0
                        fila_poste[f'Bajante {i}'] = prst.bajante if prst.bajante else 0
                        fila_poste[f'Amplificador {i}'] = prst.amplificador if prst.amplificador else 0
                        fila_poste[f'Fuentes {i}'] = prst.fuentes if prst.fuentes else 0
                        fila_poste[f'Receptor Optico {i}'] = prst.receptor_optico if prst.receptor_optico else 0
                        fila_poste[f'Antena {i}'] = prst.antena if prst.antena else 0
                        fila_poste[f'Gabinete {i}'] = prst.gabinete if prst.gabinete else 0
                        fila_poste[f'Otro {i}'] = prst.otro if prst.otro else 0
                        
                        # FOTOS Y OBS
                        fila_poste[f'RF1_PRST {i}'] = prst.rf1 if prst.rf1 else 'N/A'
                        fila_poste[f'RF2_PRST {i}'] = prst.rf2 if prst.rf2 else 'N/A'
                        fila_poste[f'Observaciones {i}'] = prst.observaciones if prst.observaciones else 'N/A'

                # 5. Agregamos la fila completa a la lista maestra
                lista_final_para_excel.append(fila_poste)

            # 6. Generación del DataFrame con TODAS las filas
            df = pd.DataFrame(lista_final_para_excel)
            
            response = HttpResponse(
                content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
            )
            # Cambiamos el nombre del archivo para usar el ID del Proyecto
            response['Content-Disposition'] = f'attachment; filename="Inventario_Proyecto_{nombre_proyecto}.xlsx"'
            
            with pd.ExcelWriter(response, engine='openpyxl') as writer:
                df.to_excel(writer, index=False, sheet_name='Reporte General')

            return response

        except Exception as e:
            return Response(
                {"error": f"Error al generar excel: {str(e)}"}, 
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


class ExportarInventarioHoyExcel(APIView):
    def get(self, request, pk):
        # NOTA: Ahora 'pk' se asume que es el ID del PROYECTO, no del inventario individual
        # FILTRO: Solo inventarios hechos HOY
        try:
            # 1. Obtener la fecha de hoy
            hoy = timezone.now().date()
            
            # 2. Buscamos todos los registros de inventario de ese proyecto HECHOS HOY
            inventarios = InventarioGeneral.objects.filter(proyecto_id=pk, fecha=hoy)
            proyecto = ProyectosInspeccion.objects.filter(pk=pk).first()
            nombre_proyecto = proyecto.nombre
            if not inventarios.exists():
                 return Response({"error": "No se encontraron inventarios para este proyecto en la fecha de hoy"}, status=404)

            lista_final_para_excel = [] # Aquí guardaremos todas las filas (postes)

            # 3. Bucle Principal: Recorremos cada poste del proyecto
            for inventario in inventarios:
                
                # Serializamos el poste actual
                serializer = InventarioGeneralSerializer(inventario).data
                
                # Obtenemos los PRSTs SOLO de este poste
                prsts_query = PrstsInspeccionados.objects.filter(inventario=inventario)

                # 4. Creamos el diccionario base (Datos del Poste)
                fila_poste = {
                    'Fecha': serializer.get('fecha'),
                    # Aseguramos acceso seguro a datos anidados
                    'Brigada': serializer.get('brigada_responsable', {}).get('user', {}).get('username', 'N/A'),
                    'N° Poste en plano': serializer.get('numero_poste_en_plano'),
                    'Coordenadas': serializer.get('coordenada'),
                    'Elementos existentes': serializer.get('elementos_existentes'),
                    'Tipo Poste': serializer.get('tipo_poste'),
                    'Material': serializer.get('material'),
                    'Altura': serializer.get('altura'),
                    'RF1_Poste': serializer.get('rf1'),
                    'RF2_Poste': serializer.get('rf2'),
                    'RF3_Poste': serializer.get('rf3'),
                    'Cantidad PRST': serializer.get('cantidad_prst', 0),
                    'Observaciones': serializer.get('observaciones'),
                }

                # 5. Bucle Interno: Agregamos las columnas dinámicas de los PRSTs
                if prsts_query.exists():
                    for i, prst in enumerate(prsts_query, start=1):
                        fila_poste[f'Cableoperador {i}'] = str(prst.cableoperador.nombre) if prst.cableoperador else 'N/A'
                        fila_poste[f'Cable {i}'] = prst.cable if prst.cable else 0
                        fila_poste[f'Caja empalme {i}'] = prst.caja_empalme if prst.caja_empalme else 0
                        fila_poste[f'Reserva {i}'] = prst.reserva if prst.reserva else 0
                        fila_poste[f'Nap {i}'] = prst.nap if prst.nap else 0
                        fila_poste[f'Bajante {i}'] = prst.bajante if prst.bajante else 0
                        fila_poste[f'Amplificador {i}'] = prst.amplificador if prst.amplificador else 0
                        fila_poste[f'Fuentes {i}'] = prst.fuentes if prst.fuentes else 0
                        fila_poste[f'Receptor Optico {i}'] = prst.receptor_optico if prst.receptor_optico else 0
                        fila_poste[f'Antena {i}'] = prst.antena if prst.antena else 0
                        fila_poste[f'Gabinete {i}'] = prst.gabinete if prst.gabinete else 0
                        fila_poste[f'Otro {i}'] = prst.otro if prst.otro else 0
                        
                        # FOTOS Y OBS
                        fila_poste[f'RF1_PRST {i}'] = prst.rf1 if prst.rf1 else 'N/A'
                        fila_poste[f'RF2_PRST {i}'] = prst.rf2 if prst.rf2 else 'N/A'
                        fila_poste[f'Observaciones {i}'] = prst.observaciones if prst.observaciones else 'N/A'

                # 6. Agregamos la fila completa a la lista maestra
                lista_final_para_excel.append(fila_poste)

            # 7. Generación del DataFrame con TODAS las filas
            df = pd.DataFrame(lista_final_para_excel)
            
            response = HttpResponse(
                content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
            )
            # Nombre del archivo con la fecha de hoy
            fecha_formateada = hoy.strftime('%d-%m-%Y')
            response['Content-Disposition'] = f'attachment; filename="Inventario_Proyecto_{nombre_proyecto}_{fecha_formateada}.xlsx"'
            
            with pd.ExcelWriter(response, engine='openpyxl') as writer:
                df.to_excel(writer, index=False, sheet_name='Reporte Hoy')

            return response

        except Exception as e:
            return Response(
                {"error": f"Error al generar excel: {str(e)}"}, 
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


class ExportarInventarioHoyTodosExcel(APIView):
    def get(self, request):
        # NOTA: Exporta TODOS los inventarios de HOY, sin importar el proyecto
        try:
            # 1. Obtener la fecha de hoy
            hoy = timezone.now().date()
            
            # 2. Buscamos todos los registros de inventario de TODOS LOS PROYECTOS hechos HOY
            inventarios = InventarioGeneral.objects.filter(fecha=hoy)
            
            if not inventarios.exists():
                 return Response({"error": "No se encontraron inventarios para la fecha de hoy"}, status=404)

            lista_final_para_excel = [] # Aquí guardaremos todas las filas (postes)

            # 3. Bucle Principal: Recorremos cada poste de todos los proyectos
            for inventario in inventarios:
                
                # Serializamos el poste actual
                serializer = InventarioGeneralSerializer(inventario).data
                
                # Obtenemos los PRSTs SOLO de este poste
                prsts_query = PrstsInspeccionados.objects.filter(inventario=inventario)

                # 4. Creamos el diccionario base (Datos del Poste)
                fila_poste = {
                    'Proyecto': inventario.proyecto.nombre,  # Agregamos el nombre del proyecto
                    'Fecha': serializer.get('fecha'),
                    # Aseguramos acceso seguro a datos anidados
                    'Brigada': serializer.get('brigada_responsable', {}).get('user', {}).get('username', 'N/A'),
                    'N° Poste en plano': serializer.get('numero_poste_en_plano'),
                    'Coordenadas': serializer.get('coordenada'),
                    'Elementos existentes': serializer.get('elementos_existentes'),
                    'Tipo Poste': serializer.get('tipo_poste'),
                    'Material': serializer.get('material'),
                    'Altura': serializer.get('altura'),
                    'RF1_Poste': serializer.get('rf1'),
                    'RF2_Poste': serializer.get('rf2'),
                    'RF3_Poste': serializer.get('rf3'),
                    'Cantidad PRST': serializer.get('cantidad_prst', 0),
                    'Observaciones': serializer.get('observaciones'),
                }

                # 5. Bucle Interno: Agregamos las columnas dinámicas de los PRSTs
                if prsts_query.exists():
                    for i, prst in enumerate(prsts_query, start=1):
                        fila_poste[f'Cableoperador {i}'] = str(prst.cableoperador.nombre) if prst.cableoperador else 'N/A'
                        fila_poste[f'Cable {i}'] = prst.cable if prst.cable else 0
                        fila_poste[f'Caja empalme {i}'] = prst.caja_empalme if prst.caja_empalme else 0
                        fila_poste[f'Reserva {i}'] = prst.reserva if prst.reserva else 0
                        fila_poste[f'Nap {i}'] = prst.nap if prst.nap else 0
                        fila_poste[f'Bajante {i}'] = prst.bajante if prst.bajante else 0
                        fila_poste[f'Amplificador {i}'] = prst.amplificador if prst.amplificador else 0
                        fila_poste[f'Fuentes {i}'] = prst.fuentes if prst.fuentes else 0
                        fila_poste[f'Receptor Optico {i}'] = prst.receptor_optico if prst.receptor_optico else 0
                        fila_poste[f'Antena {i}'] = prst.antena if prst.antena else 0
                        fila_poste[f'Gabinete {i}'] = prst.gabinete if prst.gabinete else 0
                        fila_poste[f'Otro {i}'] = prst.otro if prst.otro else 0
                        
                        # FOTOS Y OBS
                        fila_poste[f'RF1_PRST {i}'] = prst.rf1 if prst.rf1 else 'N/A'
                        fila_poste[f'RF2_PRST {i}'] = prst.rf2 if prst.rf2 else 'N/A'
                        fila_poste[f'Observaciones {i}'] = prst.observaciones if prst.observaciones else 'N/A'

                # 6. Agregamos la fila completa a la lista maestra
                lista_final_para_excel.append(fila_poste)

            # 7. Generación del DataFrame con TODAS las filas
            df = pd.DataFrame(lista_final_para_excel)
            
            response = HttpResponse(
                content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
            )
            # Nombre del archivo con la fecha de hoy
            fecha_formateada = hoy.strftime('%d-%m-%Y')
            response['Content-Disposition'] = f'attachment; filename="Inventario_General_{fecha_formateada}.xlsx"'
            
            with pd.ExcelWriter(response, engine='openpyxl') as writer:
                df.to_excel(writer, index=False, sheet_name='Reporte Hoy')

            return response

        except Exception as e:
            return Response(
                {"error": f"Error al generar excel: {str(e)}"}, 
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )