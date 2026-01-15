from django.urls import path
from . import views

urlpatterns = [
    path('list/', views.CableoperadoresList.as_view(), name='cableoperadores-list'),
    path('detail/<int:pk>/', views.CableoperadoresDetail.as_view(), name='cableoperadores-detail'),
    # path(
    #     '<int:cableoperador_pk>/notificaciones/', 
    #     views.NotificacionListByCableoperador.as_view(), 
    #     name='notificacion-by-cableoperador-list'
    # ),
]
