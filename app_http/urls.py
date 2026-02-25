from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),           
    path('tareas/', views.manejar_tareas, name='tareas'),
    path('tareas/<int:tarea_id>/', views.manejar_tarea, name='tarea_detalle'),
]