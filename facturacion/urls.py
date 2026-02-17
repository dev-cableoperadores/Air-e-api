from django.urls import path

from . import views

urlpatterns = [
    # Ruta para listar todas las facturas y crear una nueva GET y POST
    path('', views.FacturaListCreateView.as_view(), name='factura-list-create'),
    # Ruta para obtener, actualizar o eliminar una factura específica por su ID GET, PUT, PATCH y DELETE
    path('<int:pk>/', views.FacturaDetailView.as_view(), name='factura-detail'),    
    # Registros de Pago
    # Ruta para listar todos los registros de pagos y crear uno nuevo GET y POST
    path('pagos/', views.RegistroPagoListCreateView.as_view(), name='pago-list-create'),
    # Ruta para obtener, actualizar o eliminar un registro de pago específico por su ID GET, PUT, PATCH y DELETE
    path('pagos/<int:pk>/', views.RegistroPagoDetailView.as_view(), name='pago-detail'),
    # Acuerdo de Pago
    # Ruta para listar todos los acuerdos de pago y crear uno nuevo GET y POST
    path('acuerdos/', views.AcuerdoPagoListCreateView.as_view(), name='acuerdo-list-create'),
    # Ruta para obtener, actualizar o eliminar un acuerdo de pago específico por su ID GET, PUT, PATCH y DELETE
    path('acuerdos/<int:pk>/', views.AcuerdoPagoDetailView.as_view(), name='acuerdo-detail'),
]