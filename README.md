# Tutor EMI Extra Plugin

Plugin para Tutor (Open edX) que permite capturar información adicional de registro para estudiantes mexicanos.

## Descripción

Este plugin extiende Open edX con campos adicionales específicos para el contexto educativo mexicano, incluyendo:

- **CURP** (Clave Única de Registro de Población)
- **Información escolar** (nombre de escuela, CCT, grado)
- **Ubicación** (estado, municipio)
- **Contacto** (teléfono)

## Características

- ✅ Validación de CURP con expresión regular
- ✅ Normalización y validación de estados mexicanos
- ✅ API REST para capturar información adicional
- ✅ Panel de administración Django
- ✅ Autenticación mediante secreto configurable

## Instalación

1. Instalar el plugin:
```bash
pip install tutor-contrib-emi-extra
```

2. Habilitar el plugin:
```bash
tutor plugins enable emi-extra
```

3. Configurar el secreto:
```bash
tutor config save --set EMI_EXTRA_SECRET="tu-secreto-aqui"
```

4. Reconstruir las imágenes:
```bash
tutor images build openedx
```

5. Ejecutar migraciones:
```bash
tutor local run lms python manage.py migrate
```

## Uso

### API Endpoint

**POST** `/emi/api/registro-extra/`

**Headers:**
```
X-Emi-Secret: tu-secreto-aqui
Content-Type: application/json
```

**Body:**
```json
{
  "username": "estudiante123",
  "email": "estudiante@example.com",
  "nombres": "Juan Carlos",
  "primer_apellido": "García",
  "segundo_apellido": "López",
  "numero_telefono": "5551234567",
  "estado": "Ciudad de México",
  "municipio": "Benito Juárez",
  "nombre_escuela": "Escuela Primaria Miguel Hidalgo",
  "cct": "09DPR1234A",
  "grado": "5to",
  "curp": "GALJ850815HDFRRN01"
}
```

### Estados soportados

El plugin acepta los estados mexicanos en diferentes formatos:
- **Nombre completo**: "Ciudad de México", "Estado de México"
- **Códigos**: "CMX", "MEX", "BCN", etc.
- **Aliases**: "DF", "CDMX", "EDOMEX"

## Estructura del proyecto

```
tutor-contrib-emi-extra/
├── openedx_emi_extra/          # Aplicación Django
│   ├── admin.py                # Panel de administración
│   ├── apps.py                 # Configuración de la app
│   ├── models.py               # Modelo EmiExtraProfile
│   ├── serializers.py          # Serializers DRF
│   ├── urls.py                 # URLs de la API
│   ├── views.py                # Vistas de la API
│   └── migrations/             # Migraciones de BD
├── tutor_emi_extra/            # Plugin de Tutor
│   └── plugin.py               # Configuración del plugin
└── setup.py                    # Configuración del paquete
```

## Desarrollo

### Configuración local

1. Clonar el repositorio:
```bash
git clone <repository-url>
cd tutor-contrib-emi-extra
```

2. Instalar en modo desarrollo:
```bash
pip install -e .
```

3. Habilitar en Tutor:
```bash
tutor plugins enable emi-extra
```

## Licencia

[Especificar licencia]

## Contribuciones

Las contribuciones son bienvenidas. Por favor:

1. Haz fork del proyecto
2. Crea una rama para tu feature (`git checkout -b feature/amazing-feature`)
3. Commit tus cambios (`git commit -m 'Add amazing feature'`)
4. Push a la rama (`git push origin feature/amazing-feature`)
5. Abre un Pull Request