# openedx_emi_extra/serializers.py

import re
from rest_framework import serializers
from django.contrib.auth.models import User
from .models import EmiExtraProfile, ESTADOS_MX

CURP_RE = re.compile(r"^[A-Z]{4}\d{6}[HM][A-Z]{5}[A-Z0-9]\d$")

# Mapeo de códigos/alias -> nombre oficial (coherente con ESTADOS_MX)
STATE_CODE_TO_NAME = {
    "AGU": "Aguascalientes", "BCN": "Baja California", "BCS": "Baja California Sur",
    "CAM": "Campeche", "CHP": "Chiapas", "CHH": "Chihuahua", "CMX": "Ciudad de México",
    "COA": "Coahuila", "COL": "Colima", "DUR": "Durango", "GUA": "Guanajuato",
    "GRO": "Guerrero", "HID": "Hidalgo", "JAL": "Jalisco", "MEX": "Estado de México",
    "MIC": "Michoacán", "MOR": "Morelos", "NAY": "Nayarit", "NLE": "Nuevo León",
    "OAX": "Oaxaca", "PUE": "Puebla", "QUE": "Querétaro", "ROO": "Quintana Roo",
    "SLP": "San Luis Potosí", "SIN": "Sinaloa", "SON": "Sonora", "TAB": "Tabasco",
    "TAM": "Tamaulipas", "TLA": "Tlaxcala", "VER": "Veracruz", "YUC": "Yucatán",
    "ZAC": "Zacatecas",
}
# Aliases comunes
STATE_ALIASES = {
    "DF": "Ciudad de México",
    "CDMX": "Ciudad de México",
    "EDOMEX": "Estado de México",
}

VALID_STATE_NAMES = {n for (n, _) in ESTADOS_MX}  # set de nombres válidos

def normalize_estado(value: str) -> str:
    if not value:
        return value
    v = value.strip()
    # si viene en upper como código/alias
    vu = v.upper()
    if vu in STATE_CODE_TO_NAME:
        return STATE_CODE_TO_NAME[vu]
    if vu in STATE_ALIASES:
        return STATE_ALIASES[vu]
    # si ya viene como nombre
    # permite comparaciones case-insensitive contra la lista oficial
    for name in VALID_STATE_NAMES:
        if name.lower() == v.lower():
            return name
    # si no matchea, regresa tal cual; la validación fallará más abajo
    return v

class EmiExtraProfileSerializer(serializers.ModelSerializer):
    # para ligar al usuario recién creado por el registro nativo
    username = serializers.CharField(write_only=True)
    email = serializers.EmailField(write_only=True)

    # permitir 'name' como fallback de 'nombres'
    name = serializers.CharField(write_only=True, required=False, allow_blank=True, allow_null=True)

    class Meta:
        model = EmiExtraProfile
        fields = [
            "username", "email", "name",
            "nombres","primer_apellido","segundo_apellido",
            "numero_telefono","estado","municipio","nombre_escuela",
            "cct","grado","curp",
        ]

    def validate_curp(self, v):
        v = (v or "").upper().strip()
        if not CURP_RE.match(v):
            raise serializers.ValidationError("CURP inválida.")
        return v

    def validate_estado(self, v):
        v_norm = normalize_estado(v)
        if v_norm not in VALID_STATE_NAMES:
            raise serializers.ValidationError("Estado inválido.")
        return v_norm

    def validate(self, attrs):
        # Si no mandaron 'nombres' pero sí 'name', úsalo
        if not attrs.get("nombres") and attrs.get("name"):
            attrs["nombres"] = (attrs["name"] or "").strip()
        return attrs

    def create(self, data):
        username = data.pop("username")
        email = data.pop("email")
        # remove 'name' si vino
        data.pop("name", None)

        try:
            user = User.objects.get(username=username, email=email)
        except User.DoesNotExist:
            raise serializers.ValidationError("Usuario no encontrado con username/email.")

        obj, created = EmiExtraProfile.objects.get_or_create(user=user, defaults=data)
        if not created:
            for k, val in data.items():
                setattr(obj, k, val)
            obj.save()
        return obj
