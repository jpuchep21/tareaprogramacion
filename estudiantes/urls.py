from django.urls import path
from . import views 

urlpatterns = [
 
    path('', views.registro_estudiante, name='registro'),
    
   
    path('exito/', views.pagina_exito, name='exito'),
]