from django.core.management.base import BaseCommand
from turmalina.models import Consejo

TAROT = [
    "Confía en tu intuición hoy.",
    "Pon límites sanos: la Templanza pide equilibrio.",
    "No te aceleres: el Carro también sabe frenar.",
    "La Emperatriz te invita a crear algo nuevo.",
    "El Loco: probá, jugate, aprendé en el camino.",
    "El Sol: mostrale al mundo tu luz sin culpa.",
    "La Luna: escuchá tus sueños y emociones.",
    "El Mago: tenés las herramientas que necesitás.",
    "La Fuerza: amabilidad firme > fuerza bruta.",
    "La Estrella: esperanza práctica, un paso hoy.",
]

ASTRO = [
    "Sol en Virgo: ordená lo pequeño y gana claridad.",
    "Luna en Sagitario: expandí tu perspectiva.",
    "Mercurio directo: comunicate y cerrá pendientes.",
    "Venus favorece vínculos sinceros y simples.",
    "Marte: mové el cuerpo para destrabar la mente.",
    "Júpiter: pensá en grande, da un paso concreto.",
    "Saturno: sostener hábitos supera la motivación.",
    "Urano: abrí espacio a lo inesperado hoy.",
    "Neptuno: música, agua o meditación para bajar ruido.",
    "Plutón: soltá lo que ya no vibra con vos.",
]

class Command(BaseCommand):
    help = "Carga una tanda de consejos de Tarot y Astrología."

    def handle(self, *args, **options):
        creados = 0
        for texto in TAROT:
            _, was_created = Consejo.objects.get_or_create(texto=texto, tipo="tarot")
            if was_created:
                creados += 1
        for texto in ASTRO:
            _, was_created = Consejo.objects.get_or_create(texto=texto, tipo="astrologia")
            if was_created:
                creados += 1

        self.stdout.write(self.style.SUCCESS(f"Listo. Consejos creados: {creados}"))
