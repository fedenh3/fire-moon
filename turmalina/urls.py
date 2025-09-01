from django.urls import path
from . import views

urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("contacto/", views.contacto, name="contacto"),
    path("cursos/", views.cursos, name="cursos"),
    path("servicios/", views.servicios, name="servicios"),
    path("sobre-mi/", views.sobre_mi, name="sobre_mi"),
    path("productos/", views.productos, name="productos"),
    path("carrito/", views.ver_carrito, name="ver_carrito"),
    path("carrito/agregar/<int:producto_id>/", views.agregar_al_carrito, name="agregar_al_carrito"),
    path("carrito/aumentar/<int:producto_id>/", views.aumentar_cantidad, name="aumentar_cantidad"),
    path("carrito/disminuir/<int:producto_id>/", views.disminuir_cantidad, name="disminuir_cantidad"),
    path("carrito/eliminar/<int:producto_id>/", views.eliminar_del_carrito, name="eliminar_del_carrito"),
]
