from django.urls import path
from . import views

urlpatterns = [
    path('', views.listar_solicitudes, name='listar_solicitudes'),
    path('crear/', views.crear_solicitud, name='crear_solicitud'),
    path('editar/<int:id>/', views.editar_solicitud, name='editar_solicitud'),
    path('eliminar/<int:id>/', views.eliminar_solicitud, name='eliminar_solicitud'),
    path('estado/<int:id>/<str:accion>/', views.cambiar_estado, name='cambiar_estado'),

]
