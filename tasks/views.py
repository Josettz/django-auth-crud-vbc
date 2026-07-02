from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout
from django.db import IntegrityError
from django.utils import timezone
from django.contrib.auth.decorators import login_required
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib.messages.views import SuccessMessageMixin
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Task, Cargo, Empleado

from .forms import TaskForm, CargoForm, EmpleadoForm

# Create your views here.


def signup(request):
    if request.method == 'GET':
        return render(request, 'signup.html', {"form": UserCreationForm()})
    else:
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('tasks')
        return render(request, 'signup.html', {"form": form, "error": "Error al registrarse."})


@login_required
def tasks(request):
    tasks = Task.objects.filter(user=request.user, datecompleted__isnull=True)
    return render(request, 'tasks.html', {"tasks": tasks})

@login_required
def tasks_completed(request):
    tasks = Task.objects.filter(user=request.user, datecompleted__isnull=False).order_by('-datecompleted')
    return render(request, 'tasks.html', {"tasks": tasks})


@login_required
def create_task(request):
    if request.method == "GET":
        return render(request, 'create_task.html', {"form": TaskForm})
    else:
        try:
            form = TaskForm(request.POST)
            new_task = form.save(commit=False)
            new_task.user = request.user
            new_task.save()
            return redirect('tasks')
        except ValueError:
            return render(request, 'create_task.html', {"form": TaskForm, "error": "Error creating task."})


def home(request):
    return render(request, 'home.html')


@login_required
def signout(request):
    logout(request)
    return redirect('home')


def signin(request):
    if request.method == 'GET':
        return render(request, 'signin.html', {"form": AuthenticationForm()})
    else:
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('tasks')
        return render(request, 'signin.html', {"form": form, "error": "Usuario o contraseña incorrectos."})

@login_required
def task_detail(request, task_id):
    if request.method == 'GET':
        task = get_object_or_404(Task, pk=task_id, user=request.user)
        form = TaskForm(instance=task)
        return render(request, 'task_detail.html', {'task': task, 'form': form})
    else:
        try:
            task = get_object_or_404(Task, pk=task_id, user=request.user)
            form = TaskForm(request.POST, instance=task)
            form.save()
            return redirect('tasks')
        except ValueError:
            return render(request, 'task_detail.html', {'task': task, 'form': form, 'error': 'Error updating task.'})

@login_required
def complete_task(request, task_id):
    task = get_object_or_404(Task, pk=task_id, user=request.user)
    if request.method == 'POST':
        task.datecompleted = timezone.now()
        task.save()
        return redirect('tasks')

@login_required
def delete_task(request, task_id):
    task = get_object_or_404(Task, pk=task_id, user=request.user)
    if request.method == 'POST':
        task.delete()
        return redirect('tasks')

# ===== VBC: CRUD CARGOS =====

class CargoListView(LoginRequiredMixin, ListView):
    model = Cargo
    template_name = 'cargo_list.html'
    context_object_name = 'cargos'

class CargoCreateView(LoginRequiredMixin, SuccessMessageMixin, CreateView):
    model = Cargo
    form_class = CargoForm
    template_name = 'cargo_form.html'
    success_url = reverse_lazy('cargo_list')
    success_message = "Cargo creado exitosamente."
    extra_context = {'accion': 'Crear'}

class CargoUpdateView(LoginRequiredMixin, SuccessMessageMixin, UpdateView):
    model = Cargo
    form_class = CargoForm
    template_name = 'cargo_form.html'
    success_url = reverse_lazy('cargo_list')
    success_message = "Cargo actualizado exitosamente."
    extra_context = {'accion': 'Editar'}

class CargoDeleteView(LoginRequiredMixin, DeleteView):
    model = Cargo
    template_name = 'cargo_confirm_delete.html'
    context_object_name = 'cargo'
    success_url = reverse_lazy('cargo_list')

# ===== VBC: CRUD EMPLEADOS =====

class EmpleadoListView(LoginRequiredMixin, ListView):
    model = Empleado
    template_name = 'empleado_list.html'
    context_object_name = 'empleados'

class EmpleadoCreateView(LoginRequiredMixin, SuccessMessageMixin, CreateView):
    model = Empleado
    form_class = EmpleadoForm
    template_name = 'empleado_form.html'
    success_url = reverse_lazy('empleado_list')
    success_message = "Empleado creado exitosamente."
    extra_context = {'accion': 'Crear'}

class EmpleadoUpdateView(LoginRequiredMixin, SuccessMessageMixin, UpdateView):
    model = Empleado
    form_class = EmpleadoForm
    template_name = 'empleado_form.html'
    success_url = reverse_lazy('empleado_list')
    success_message = "Empleado actualizado exitosamente."
    extra_context = {'accion': 'Editar'}

class EmpleadoDeleteView(LoginRequiredMixin, DeleteView):
    model = Empleado
    template_name = 'empleado_confirm_delete.html'
    context_object_name = 'empleado'
    success_url = reverse_lazy('empleado_list')