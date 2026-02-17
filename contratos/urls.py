from django.urls import path
from rest_framework.routers import DefaultRouter
from . import views

urlpatterns = [
    # Ruta para listar todos los contratos y crear uno nuevo GET y POST
    path('list/', views.ContratoViewSet.as_view(), name='contratos-list'),
    # Ruta para obtener, actualizar o eliminar un contrato específico por su ID GET, PUT, PATCH y DELETE
    path('list/<int:pk>/', views.ContratoDetailViewSet.as_view(), name='contratos-detail'),
]