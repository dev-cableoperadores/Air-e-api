from django.urls import path
from .views import ExportarGPSExcelView, ExportarInventarioGeneralExcel, ExportarInventarioHoyExcel, ExportarInventarioHoyTodosExcel

urlpatterns = [
    path('exportar-gps/<int:pk>/', ExportarGPSExcelView.as_view(), name='exportar-gps'),
    path('exportar-inventario/<int:pk>', ExportarInventarioGeneralExcel.as_view(), name='exportar-inventario'),
    path('exportar-inventario-hoy/', ExportarInventarioHoyTodosExcel.as_view(), name='exportar-inventario-hoy-todos'),
    path('exportar-inventario-hoy/<int:pk>', ExportarInventarioHoyExcel.as_view(), name='exportar-inventario-hoy'),
]

