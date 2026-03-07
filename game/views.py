from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import CatRol, CatPais, CatPersonaje, ConfiguracionUsuario


def index(request):
    return render(request, "index.html")


def login_view(request):
    if request.user.is_authenticated:
        return redirect("character_selection")
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        if user and not user.esta_baneado:
            login(request, user)
            return redirect("character_selection")
        messages.error(request, "Usuario o contraseña incorrectos.")
    return render(request, "login.html")


def register_view(request):
    if request.user.is_authenticated:
        return redirect("character_selection")
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm = request.POST.get("confirm_password")
        pais_id = request.POST.get("id_pais")
        terminos = request.POST.get("acepto_terminos")

        if password != confirm:
            messages.error(request, "Las contraseñas no coinciden.")
        elif not terminos:
            messages.error(request, "Debes aceptar los términos y condiciones.")
        elif len(password) < 8:
            messages.error(request, "La contraseña debe tener mínimo 8 caracteres.")
        else:
            from .models import Usuario

            if Usuario.objects.filter(username=username).exists():
                messages.error(request, "Ese nombre de usuario ya existe.")
            elif Usuario.objects.filter(email=email).exists():
                messages.error(request, "Ese email ya está registrado.")
            else:
                rol = CatRol.objects.get(nombre_rol="JUGADOR")
                pais = CatPais.objects.filter(id=pais_id).first()
                user = Usuario.objects.create_user(
                    username=username, email=email, password=password
                )
                user.id_rol = rol
                user.id_pais = pais
                user.nombre_mostrar = username
                user.acepto_terminos = True
                user.save()
                ConfiguracionUsuario.objects.create(id_usuario=user)
                login(request, user)
                return redirect("character_selection")

    paises = CatPais.objects.filter(activo=True)
    return render(request, "register.html", {"paises": paises})


def logout_view(request):
    logout(request)
    return redirect("index")


@login_required(login_url="/login/")
def character_selection(request):
    personajes = CatPersonaje.objects.filter(activo=True)
    return render(request, "character_selection.html", {"personajes": personajes})


@login_required(login_url="/login/")
def profile(request):
    return render(request, "profile.html", {"usuario": request.user})


def leaderboard(request):
    return render(request, "leaderboard.html")


def admin_dashboard(request):
    return render(request, "admin_dashboard.html")


@login_required(login_url="/login/")
def level_selection(request):
    return render(request, "level_selection.html")


@login_required(login_url="/login/")
def leaderboard(request):
    return render(request, "leaderboard.html")


@login_required(login_url="/login/")
def settings_view(request):
    paises = CatPais.objects.filter(activo=True)
    return render(
        request,
        "settings.html",
        {
            "usuario": request.user,
            "paises": paises,
        },
    )
