from django.urls import path
from .views import ExportarGPSExcelView, ExportarInventarioGeneralExcel, ExportarInventarioHoyExcel, ExportarInventarioHoyTodosExcel

urlpatterns = [
    # Ruta para exportar datos datos de kmzimportados a Excel por ID de contrato
    path('exportar-gps/<int:pk>/', ExportarGPSExcelView.as_view(), name='exportar-gps'),
    # Ruta para exportar datos de inventarios a Excel por ID de proyecto
    path('exportar-inventario/<int:pk>', ExportarInventarioGeneralExcel.as_view(), name='exportar-inventario'),
    # Ruta para exportar datos de inventarios de hoy a Excel
    path('exportar-inventario-hoy/', ExportarInventarioHoyTodosExcel.as_view(), name='exportar-inventario-hoy-todos'),
    # Ruta para exportar datos de inventarios de hoy a Excel por ID de proyecto
    path('exportar-inventario-hoy/<int:pk>', ExportarInventarioHoyExcel.as_view(), name='exportar-inventario-hoy'),
]

