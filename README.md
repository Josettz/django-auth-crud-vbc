# Django Auth CRUD (VBC)

Aplicación web Django con autenticación de usuarios y CRUD combinando **Vistas Basadas en Funciones (FBV)** y **Vistas Basadas en Clases (CBV)**.

## Autor

**Jose Antonio Torres Torres**  
4to Semestre - Ingeniería en Software  
UNEMI - Universidad Estatal de Milagro

## Tecnologías

- Python 3.14+
- Django 6.0
- SQLite (desarrollo) / PostgreSQL (producción)
- django-crispy-forms + crispy-bootstrap5
- WhiteNoise (archivos estáticos)
- Gunicorn (producción)

## Funcionalidades

### Autenticación
- Registro (`/signup/`)
- Inicio de sesión (`/signin/`)
- Cierre de sesión (`/logout/`)

### Tareas (FBV)
- Crear tarea
- Listar tareas pendientes y completadas
- Editar, completar y eliminar tarea
- Cada tarea pertenece a un usuario

### Cargos (CBV)
- CRUD completo con `ListView`, `CreateView`, `UpdateView`, `DeleteView`

### Empleados (CBV)
- CRUD completo vinculado a Cargos mediante ForeignKey

## Instalación

```bash
python3 -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## Variables de entorno (producción)

| Variable | Descripción |
|---|---|
| `DATABASE_URL` | URL de conexión a PostgreSQL |
| `SECRET_KEY` | Clave secreta de Django |
| `RENDER_EXTERNAL_HOSTNAME` | Hostname asignado por Render |

## Despliegue en Render

1. Conectar repositorio
2. Crear servicio Web
3. Comando de inicio: `gunicorn djangocrud.wsgi`
4. Agregar variables de entorno necesarias
