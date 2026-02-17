from django.urls import path
from . import views

urlpatterns = [
    # Ruta para listar todos los cableoperadores y crear uno nuevo GET y POST
    path('list/', views.CableoperadoresList.as_view(), name='cableoperadores-list'),
    # Ruta para obtener, actualizar o eliminar un cableoperador específico por su ID GET, PUT, PATCH y DELETE
    path('detail/<int:pk>/', views.CableoperadoresDetail.as_view(), name='cableoperadores-detail'),
    # Ruta para listar todas las notificaciones y crear una nueva GET y POST
    path('<int:cableoperador_pk>/notificaciones/', views.NotificacionListByCableoperador.as_view(), name='notificacion-by-cableoperador-list'),
]
