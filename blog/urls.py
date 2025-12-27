from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("autor/nuevo/", views.nuevo_autor, name="nuevo_autor"),
    path("categoria/nueva/", views.nueva_categoria, name="nueva_categoria"),
    path("post/nuevo/", views.nuevo_post, name="nuevo_post"),
    path("buscar/", views.buscar_post, name="buscar_post"),
]
