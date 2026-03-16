from django.urls import path
from . import views
urlpatterns = [
    # Ruta para listar y crear ingresos de proyectos
    path('ingreso/', views.IngresoProyectoView.as_view(), name='ingreso-proyectos'),
    # Ruta para obtener, actualizar o eliminar un ingreso de proyecto específico por su ID
    path('ingreso/<str:pk>/', views.SingleIngresoProyectoView.as_view(), name='single-ingreso-proyecto'),
    # Ruta para listar ingresos de proyectos que no están vinculados a ningún proyecto
    path('ingreso-no-vinculados/', views.IngresosNoVinculadosListView.as_view(), name='ingresos-no-vinculados'),
    path('notificaciones/',      views.mis_notificaciones, name='notificaciones'),
    path('notificaciones/leer/', views.marcar_leidas,      name='notificaciones-leer'),
    # --------------------------------------------------------------------------------------------------------------
    # --------------------------------------------------------------------------------------------------------------
    
    # Ruta para listar proyectos, obtener detalles de un proyecto específico por su ID, y otras operaciones relacionadas con proyectos
    path('list/', views.ProyectosView.as_view(), name='proyectos'),
    path('single/<str:pk>/', views.SingleProyectoView.as_view(), name='single-proyecto'),
    # Ruta para asignar proyectos a inspectores
    path('asignacion/', views.ProyectosInspeccionView.as_view(), name='asignacion-proyectos'),
    # Ruta para obtener, actualizar o eliminar una asignación de proyecto a inspector específico por su ID
    path('asignacion/<int:pk>/', views.SingleProyectosInspeccionView.as_view(), name='single-asignacion-proyecto'),
    # --------------------------------------------------------------------------------------------------------------
    # --------------------------------------------------------------------------------------------------------------

    # Ruta para listar y crear inventarios generales
    path('inventario/', views.InventarioGeneralView.as_view(), name='inventario-general'),
    path('inventario/<int:pk>/', views.SingleInventarioGeneralView.as_view(), name='single-inventario-general'),
    # --------------------------------------------------------------------------------------------------------------
    #---------------------------------------------------------------------------------------------------------------
    # Rutas para listar y crear registros de postes inspeccionados, y obtener detalles de un registro específico por su ID
    path('prsts-inspeccionados/', views.PrstsInspeccionadosView.as_view(), name='prsts-inspeccionados'),
    path('prsts-inspeccionados/<int:pk>/', views.SinglePrstsInspeccionadosView.as_view(), name='single-prsts-inspeccionados'),
]