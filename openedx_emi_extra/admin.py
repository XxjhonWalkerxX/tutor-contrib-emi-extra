from django.contrib import admin
from .models import EmiExtraProfile

@admin.register(EmiExtraProfile)
class EmiExtraProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "curp", "estado", "municipio", "cct", "grado")
    search_fields = ("user__username", "user__email", "curp", "cct", "nombre_escuela")
