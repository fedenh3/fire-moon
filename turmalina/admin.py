from django.contrib import admin
from .models import Consejo

# Register your models here.
from django.contrib import admin
from .models import Producto, Servicio, Curso

admin.site.register(Producto)
admin.site.register(Servicio)
admin.site.register(Curso)

@admin.register(Consejo)
class ConsejoAdmin(admin.ModelAdmin):
    list_display = ("texto",)
    
