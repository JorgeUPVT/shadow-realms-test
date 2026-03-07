from django.contrib import admin
from django.urls import path
from game import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.index, name="index"),
    path("login/", views.login_view, name="login"),
    path("register/", views.register_view, name="register"),
    path("logout/", views.logout_view, name="logout"),
    path("seleccion/", views.character_selection, name="character_selection"),
    path("perfil/", views.profile, name="profile"),
    path("niveles/", views.level_selection, name="level_selection"),
    path("ranking/", views.leaderboard, name="leaderboard"),
    path("configuracion/", views.settings_view, name="settings"),
    path("admin-dashboard/", views.admin_dashboard, name="admin_dashboard"),
]
