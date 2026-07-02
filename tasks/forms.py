from django.forms import ModelForm
from .models import Task, Cargo, Empleado

class TaskForm(ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'description', 'important']

class CargoForm(ModelForm):
    class Meta:
        model = Cargo
        fields = '__all__'

class EmpleadoForm(ModelForm):
    class Meta:
        model = Empleado
        fields = '__all__'