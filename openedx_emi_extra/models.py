from django.db import models
from django.contrib.auth.models import User

ESTADOS_MX = [
    ("Aguascalientes","Aguascalientes"),("Baja California","Baja California"),
    ("Baja California Sur","Baja California Sur"),("Campeche","Campeche"),
    ("Chiapas","Chiapas"),("Chihuahua","Chihuahua"),("Ciudad de México","Ciudad de México"),
    ("Coahuila","Coahuila"),("Colima","Colima"),("Durango","Durango"),
    ("Guanajuato","Guanajuato"),("Guerrero","Guerrero"),("Hidalgo","Hidalgo"),
    ("Jalisco","Jalisco"),("México","México"),("Michoacán","Michoacán"),
    ("Morelos","Morelos"),("Nayarit","Nayarit"),("Nuevo León","Nuevo León"),
    ("Oaxaca","Oaxaca"),("Puebla","Puebla"),("Querétaro","Querétaro"),
    ("Quintana Roo","Quintana Roo"),("San Luis Potosí","San Luis Potosí"),
    ("Sinaloa","Sinaloa"),("Sonora","Sonora"),("Tabasco","Tabasco"),
    ("Tamaulipas","Tamaulipas"),("Tlaxcala","Tlaxcala"),("Veracruz","Veracruz"),
    ("Yucatán","Yucatán"),("Zacatecas","Zacatecas"),
]

class EmiExtraProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="emi_extra")
    nombres = models.CharField(max_length=100)
    primer_apellido = models.CharField(max_length=100)
    segundo_apellido = models.CharField(max_length=100, blank=True)
    numero_telefono = models.CharField(max_length=20)
    estado = models.CharField(max_length=30, choices=ESTADOS_MX)
    municipio = models.CharField(max_length=100)
    nombre_escuela = models.CharField(max_length=150)
    cct = models.CharField(max_length=30)
    grado = models.CharField(max_length=30)
    curp = models.CharField(max_length=18, unique=True)

    class Meta:
        db_table = "emi_extra_profile"

    def __str__(self):
        return f"{self.user.username} - {self.curp}"
