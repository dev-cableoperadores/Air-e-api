from django.urls import path
from .views import *

urlpatterns = [
    # Ruta para listar todos los inspectores y crear uno nuevo GET y POST
    path('', InspectoresView.as_view(), name='inspectores-list'),
    # Ruta para obtener, actualizar o eliminar un inspector específico por su ID GET, PUT, PATCH y DELETE
    path('<int:user_id>/', SingleInspectoresView.as_view(), name='inspectores-detail'),
    # Rutas para manejar la importación de archivos KMZ, incluyendo listar y crear
    path('kmz-imports/', KMZImportListCreateView.as_view(), name='kmz-import-list-create'),
    # Ruta para obtener, actualizar o eliminar un archivo KMZ específico por su ID GET, PUT, PATCH y DELETE
    path('kmz-imports/<int:pk>/', KMZImportDetailView.as_view(), name='kmz-import-detail'),
    # Rutas para listar archivos KMZ importados que no están vinculados a ningún proyecto o contrato, y para listar aquellos que han sido inspeccionados.
    path('kmz-imports-novinculados/', KMZImportNOVinculados.as_view(), name='kmz-import-novinculados'),
    # Ruta para listar archivos KMZ importados que no han sido inspeccionados.
    path('kmz-imports-noinspeccionados/', KMZImportInspeccionadosView.as_view(), name='kmz-import-inspeccionados'),
]