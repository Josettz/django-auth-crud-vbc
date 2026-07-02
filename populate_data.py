import os
import django
from datetime import date

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'djangocrud.settings')
django.setup()

from django.contrib.auth.models import User
from tasks.models import Cargo, Empleado, Task

# Crear usuario de prueba
user, _ = User.objects.get_or_create(
    username='testuser',
    defaults={'email': 'test@example.com'}
)
user.set_password('testpass123')
user.save()
print(f'Usuario testuser creado: testuser / testpass123')

# Cargos
cargos_data = [
    {'nombre': 'Gerente General', 'descripcion': 'Dirección general de la empresa'},
    {'nombre': 'Desarrollador Senior', 'descripcion': 'Desarrollo de software avanzado'},
    {'nombre': 'Desarrollador Junior', 'descripcion': 'Desarrollo de software'},
    {'nombre': 'Diseñador UX/UI', 'descripcion': 'Diseño de interfaces'},
    {'nombre': 'Analista de Datos', 'descripcion': ''},
]

cargos = []
for c in cargos_data:
    cargo, _ = Cargo.objects.get_or_create(nombre=c['nombre'], defaults={'descripcion': c['descripcion']})
    cargos.append(cargo)
    print(f'Cargo creado: {cargo.nombre}')

# Empleados
empleados_data = [
    {'nombres': 'Carlos', 'apellidos': 'Mendoza', 'correo': 'carlos@empresa.com', 'sueldo': 5000.00, 'fecha_ingreso': '2023-01-15', 'cargo': cargos[0]},
    {'nombres': 'María', 'apellidos': 'López', 'correo': 'maria@empresa.com', 'sueldo': 3500.00, 'fecha_ingreso': '2023-03-20', 'cargo': cargos[1]},
    {'nombres': 'Juan', 'apellidos': 'Pérez', 'correo': 'juan@empresa.com', 'sueldo': 2500.00, 'fecha_ingreso': '2024-06-01', 'cargo': cargos[2]},
    {'nombres': 'Ana', 'apellidos': 'García', 'correo': 'ana@empresa.com', 'sueldo': 3000.00, 'fecha_ingreso': '2024-09-10', 'cargo': cargos[3]},
    {'nombres': 'Pedro', 'apellidos': 'Ramírez', 'correo': 'pedro@empresa.com', 'sueldo': 2800.00, 'fecha_ingreso': '2025-02-15', 'cargo': cargos[4]},
]

for e in empleados_data:
    empleado, _ = Empleado.objects.get_or_create(
        correo=e['correo'],
        defaults={
            'nombres': e['nombres'],
            'apellidos': e['apellidos'],
            'sueldo': e['sueldo'],
            'fecha_ingreso': e['fecha_ingreso'],
            'cargo': e['cargo'],
        }
    )
    print(f'Empleado creado: {empleado.nombres} {empleado.apellidos}')

# Tareas de ejemplo
tasks_data = [
    {'title': 'Revisar reporte mensual', 'description': 'Revisar y aprobar el reporte del mes', 'user': user},
    {'title': 'Actualizar dependencias', 'description': 'Actualizar paquetes del proyecto backend', 'user': user},
    {'title': 'Corregir bug en login', 'description': 'Error 500 al iniciar sesión con Google', 'user': user},
    {'title': 'Diseñar nueva landing page', 'description': 'Crear prototipo en Figma', 'user': user},
    {'title': 'Preparar presentación', 'description': 'Slides para la reunión del viernes', 'user': user},
]

for t in tasks_data:
    task, _ = Task.objects.get_or_create(
        title=t['title'],
        defaults={'description': t['description'], 'user': t['user']}
    )
    print(f'Tarea creada: {task.title}')

print('\n¡Datos poblados exitosamente!')
print(f'\nSuperadmin: admin / admin123')
print(f'Usuario: testuser / testpass123')
