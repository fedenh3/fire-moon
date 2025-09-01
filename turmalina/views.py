
from django.core.mail import send_mail
from django.conf import settings
from django.shortcuts import render, redirect, get_object_or_404
from .forms import ContactoForm
from django.utils import timezone
from .models import Consejo
import datetime


# Create your views here.

from .models import Servicio, Producto, Curso, Testimonio

def inicio(request):
    servicios = Servicio.objects.all()
    productos = Producto.objects.all()
    cursos = Curso.objects.all()
    hoy = datetime.date.today()
    consejos = list(Consejo.objects.all())
    consejo = None
    testimonios = Testimonio.objects.all()
    
    if consejos:
        index = hoy.toordinal() % len(consejos) #cambia cada dia
        consejo = consejos[index]
    
    return render(request, "inicio.html", {"servicios": servicios, "productos": productos, "cursos": cursos, "consejo": consejo, "testimonios": testimonios})



def servicios(request):
    servicios = [
        {"nombre": "carta natal", "descripcion": "para el alma", "precio": 2000},
        {"nombre": "revo solar", "descripcion": "tuya y de nadie mas", "precio": 3500},
        {"nombre": "tarot express", "descripcion": "si te hicieron algo, las cartas lo dicen", "precio": 750},
        {"nombre": "mediumnidad", "descripcion": "canalización y mensajes desde el más allá", "precio": 2500},
        {"nombre": "consulta astrológica", "descripcion": "orientación personalizada con tu carta natal", "precio": 2200},
        {"nombre": "sinastría", "descripcion": "compatibilidad y vínculos entre dos personas", "precio": 2800},
    ]
    return render(request, "servicios.html", {"servicios": servicios})

def productos(request):
    lista_productos = Producto.objects.all()
    return render(request, "productos.html", {"productos": lista_productos})

def cursos(request):
    cursos = [
        {"nombre": "Tarot", "descripcion": "Aprende a interpretar las cartas y su simbología.", "precio": 1200},
        {"nombre": "Mediumnidad", "descripcion": "Desarrolla la conexión con el mundo espiritual.", "precio": 2000},
        {"nombre": "Retorno de Saturno", "descripcion": "Entiende este tránsito clave en tu vida.", "precio": 1800},
        {"nombre": "Quirón y Juno", "descripcion": "Explora el sanador herido y la pareja interior.", "precio": 1500},
        {"nombre": "Astrología Nivel 1", "descripcion": "Introducción a la astrología: signos, casas y planetas.", "precio": 1000},
        {"nombre": "Astrología Nivel 2", "descripcion": "Aspectos, tránsitos y técnicas intermedias.", "precio": 1300},
        {"nombre": "Astrología Nivel 3", "descripcion": "Profundización en técnicas predictivas y kármicas.", "precio": 1600},
    ]
    return render(request, "cursos.html", {"cursos": cursos})

def sobre_mi(request):
    return render(request, 'sobre_mi.html')

def contacto(request):
    mensaje_exito = None

    if request.method == "POST":
        form = ContactoForm(request.POST)
        if form.is_valid():
            nombre = form.cleaned_data["nombre"]
            email = form.cleaned_data["email"]
            mensaje = form.cleaned_data["mensaje"]

            # Enviar email
            send_mail(
                subject=f"Nuevo mensaje de {nombre}",
                message=f"De: {email}\n\n{mensaje}",
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=["sirianmart@gmail.com"],
            )

            mensaje_exito = "Tu mensaje fue enviado correctamente."
            form = ContactoForm()  # limpiar formulario
    else:
        form = ContactoForm()

    return render(request, "contacto.html", {"form": form, "mensaje_exito": mensaje_exito})

from django.views.decorators.http import require_POST

def agregar_al_carrito(request, producto_id):
    carrito = request.session.get("carrito", {})

    if str(producto_id) in carrito:
        carrito[str(producto_id)]["cantidad"] += 1
    else:
        producto = get_object_or_404(Producto, id=producto_id)
        carrito[str(producto_id)] = {
            "nombre": producto.nombre,
            "precio": float(producto.precio),
            "cantidad": 1,
        }

    request.session["carrito"] = carrito
    return redirect("productos")

def ver_carrito(request):
    carrito = request.session.get("carrito", {})
    total = sum(item["precio"] * item["cantidad"] for item in carrito.values())
    return render(request, "carrito.html", {"carrito": carrito, "total": total})


def aumentar_cantidad(request, producto_id):
    carrito = request.session.get("carrito", {})
    if str(producto_id) in carrito:
        carrito[str(producto_id)]["cantidad"] += 1
        request.session["carrito"] = carrito
    return redirect("ver_carrito")

def disminuir_cantidad(request, producto_id):
    carrito = request.session.get("carrito", {})
    if str(producto_id) in carrito:
        carrito[str(producto_id)]["cantidad"] -= 1
        if carrito[str(producto_id)]["cantidad"] <= 0:
            del carrito[str(producto_id)]
        request.session["carrito"] = carrito
    return redirect("ver_carrito")

def eliminar_del_carrito(request, producto_id):
    carrito = request.session.get("carrito", {})
    if str(producto_id) in carrito:
        del carrito[str(producto_id)]
        request.session["carrito"] = carrito
    return redirect("ver_carrito")




