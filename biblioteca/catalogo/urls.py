from django.urls import path
from . import views

urlpatterns = [
    path('', views.principal, name='principal'),
    path('autor/<int:pk>', views.autor, name='autor'),
    path('libro/<int:pk>', views.libro, name='libro'),
    path('prestamo/<int:pk>', views.prestamo, name='prestamo'),
    path('perfil/<int:pk>', views.perfil, name='perfil'),
    path('editorial/<int:pk>', views.editorial, name='editorial'),
]
