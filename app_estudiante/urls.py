from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='inicio'),
    path('<int:id>', views.ver_estudiante, name='ver_estudiante'),
    path('agregar/', views.agregar_estudiante, name='agregar_estudiante'),
    path('editar/<int:id>/', views.editar_estudiante, name='editar_estudiante'),
    path('borrar/<int:id>/', views.borrar_estudiante, name='borrar_estudiante'),
]
