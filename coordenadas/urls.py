from django.urls import path
from .views import ExportarGPSExcelView, ExportarInventarioGeneralExcel

urlpatterns = [
    path('exportar-gps/<int:pk>/', ExportarGPSExcelView.as_view(), name='exportar-gps'),
    path('exportar-inventario/<int:pk>', ExportarInventarioGeneralExcel.as_view(), name='exportar-inventario'),
]

