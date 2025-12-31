from django.urls import path

from . import views

urlpatterns = [
    path('', views.FacturaListCreateView.as_view(), name='factura-list-create'),
    path('<int:pk>/', views.FacturaDetailView.as_view(), name='factura-detail'),    
    # Registros de Pago
    path('pagos/', views.RegistroPagoListCreateView.as_view(), name='pago-list-create'),
    path('pagos/<int:pk>/', views.RegistroPagoDetailView.as_view(), name='pago-detail'),
    path('acuerdos/', views.AcuerdoPagoListCreateView.as_view(), name='acuerdo-list-create'),
    path('acuerdos/<int:pk>/', views.AcuerdoPagoDetailView.as_view(), name='acuerdo-detail'),
]