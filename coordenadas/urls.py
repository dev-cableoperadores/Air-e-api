from django.urls import path
from .views import ExportarGPSExcelView

urlpatterns = [
    path('exportar-gps/<int:pk>/', ExportarGPSExcelView.as_view(), name='exportar-gps'),
]

