from django.urls import path
from . import views
urlpatterns = [
    path('ingreso/', views.IngresoProyectoView.as_view(), name='ingreso-proyectos'),
    path('ingreso/<str:pk>/', views.SingleIngresoProyectoView.as_view(), name='single-ingreso-proyecto'),
    path('ingreso-no-vinculados/', views.IngresosNoVinculadosListView.as_view(), name='ingresos-no-vinculados'),
    path('list/', views.ProyectosView.as_view(), name='proyectos'),
    path('single/<str:pk>/', views.SingleProyectoView.as_view(), name='single-proyecto'),
    #----------------------------------------------------
    path('asignacion/', views.ProyectosInspeccionView.as_view(), name='asignacion-proyectos'),
    path('asignacion/<str:pk>/', views.SingleProyectosInspeccionView.as_view(), name='single-asignacion-proyecto'),
    
    path('inventario/', views.InventarioGeneralView.as_view(), name='inventario-general'),
    path('inventario/<str:pk>/', views.SingleInventarioGeneralView.as_view(), name='single-inventario-general'),
    #----------------------------------------------------
    path('prsts-inspeccionados/', views.PrstsInspeccionadosView.as_view(), name='prsts-inspeccionados'),
    path('prsts-inspeccionados/<str:pk>/', views.SinglePrstsInspeccionadosView.as_view(), name='single-prsts-inspeccionados'),
]