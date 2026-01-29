from django.urls import path
from .views import *

urlpatterns = [
    path('', InspectoresView.as_view(), name='inspectores-list'),
    path('<int:pk>/', SingleInspectoresView.as_view(), name='inspectores-detail'),
    path('kmz-imports/', KMZImportListCreateView.as_view(), name='kmz-import-list-create'),
    path('kmz-imports/<int:pk>/', KMZImportDetailView.as_view(), name='kmz-import-detail'),
    path('kmz-imports-novinculados/', KMZImportNOVinculados.as_view(), name='kmz-import-novinculados'),
    path('kmz-imports-noinspeccionados/', KMZImportInspeccionadosView.as_view(), name='kmz-import-inspeccionados'),
]