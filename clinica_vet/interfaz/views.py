from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Mascota, Propietario, Cita
from .forms import (
    MascotaForm,
    PropietarioForm,
    CitaForm,
    RegistroUsuarioForm,
)


# 🏠 Página de inicio
@login_required
def inicio(request):
    return render(request, 'inicio.html')


# 🩺 Página de servicios
@login_required
def servicios(request):
    return render(request, 'servicios.html')


# 🛠️ Página en construcción
@login_required
def placeholder(request):
    return render(request, 'placeholder.html')


def registro(request):
    if request.user.is_authenticated:
        return redirect('interfaz:inicio')

    if request.method == 'POST':
        form = RegistroUsuarioForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(
                request,
                'Usuario creado correctamente. Ahora inicia sesión.'
            )
            return redirect('login')
    else:
        form = RegistroUsuarioForm()

    return render(request, 'registration/signup.html', {'form': form})


# 👤 Crear propietario nuevo
@login_required
def propietario_create(request):
    if request.method == 'POST':
        form = PropietarioForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('interfaz:propietario_list')  # ✅ con namespace
    else:
        form = PropietarioForm()
    return render(
        request,
        'propietarios/propietario_form.html',
        {'form': form}
    )


# 📋 Ver listado de propietarios
@login_required
def propietario_list(request):
    propietarios = Propietario.objects.all()
    return render(
        request,
        'propietarios/propietario_list.html',
        {'propietarios': propietarios}
    )


# ✏️ Editar un propietario existente
@login_required
def propietario_editar(request, pk):
    propietario = get_object_or_404(Propietario, pk=pk)
    if request.method == 'POST':
        form = PropietarioForm(request.POST, instance=propietario)
        if form.is_valid():
            form.save()
            return redirect('interfaz:propietario_list')  # ✅ con namespace
    else:
        form = PropietarioForm(instance=propietario)
    return render(
        request,
        'propietarios/propietario_form.html',
        {'form': form}
    )


# 🗑️ Eliminar un propietario
@login_required
def propietario_eliminar(request, pk):
    propietario = get_object_or_404(Propietario, pk=pk)
    if request.method == 'POST':
        propietario.delete()
        return redirect('interfaz:propietario_list')
    return render(
        request,
        'propietarios/propietario_confirm_delete.html',
        {'propietario': propietario}
    )


# 🐶 Crear mascota nueva
@login_required
def mascota_create(request):
    if request.method == 'POST':
        form = MascotaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('interfaz:mascota_list')
    else:
        form = MascotaForm()
    return render(request, 'mascotas/mascota_form.html', {'form': form})


# 🐾 Ver lista de mascotas
@login_required
def mascota_list(request):
    mascotas = Mascota.objects.select_related('propietario').all()
    return render(
        request,
        'mascotas/mascota_list.html',
        {'mascotas': mascotas}
    )


# Editar Mascota✍️
@login_required
def mascota_editar(request, pk):
    mascota = get_object_or_404(Mascota, pk=pk)
    if request.method == 'POST':
        form = MascotaForm(request.POST, instance=mascota)
        if form.is_valid():
            form.save()
            return redirect('interfaz:mascota_list')
    else:
        form = MascotaForm(instance=mascota)
    return render(request, 'mascotas/mascota_form.html', {'form': form})


# 🗑️ Eliminar mascota
@login_required
def mascota_eliminar(request, pk):
    mascota = get_object_or_404(Mascota, pk=pk)
    if request.method == 'POST':
        mascota.delete()
        return redirect('interfaz:mascota_list')


# 🗓️ Lista de citas
@login_required
def cita_list(request):
    citas = Cita.objects.select_related(
        'mascota',
        'mascota__propietario'
    ).all()
    return render(
        request,
        'citas/cita_list.html',
        {'citas': citas}
    )


# Crear cita
@login_required
def cita_create(request):
    form = CitaForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('interfaz:cita_list')
    return render(
        request,
        'citas/cita_form.html',
        {
            'form': form,
            'titulo': 'Crear cita'
        }
    )


# Editar/actualizar cita
@login_required
def cita_update(request, pk):
    cita = get_object_or_404(Cita, pk=pk)
    form = CitaForm(request.POST or None, instance=cita)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('interfaz:cita_list')
    return render(
        request,
        'citas/cita_form.html',
        {
            'form': form,
            'titulo': 'Editar cita'
        }
    )


# Eliminar cita (con confirmación simple)
@login_required
def cita_delete(request, pk):
    cita = get_object_or_404(Cita, pk=pk)
    if request.method == 'POST':
        cita.delete()
        return redirect('interfaz:cita_list')
    return render(
        request,
        'citas/cita_confirm_delete.html',
        {'cita': cita}
    )
