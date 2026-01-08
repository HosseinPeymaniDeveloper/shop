from django.urls import path
from django.contrib.auth import views as auth_views
from .views import CustomLoginView, register, logout_view

app_name = "accounts"

urlpatterns = [
    path(
        "login/",
        CustomLoginView.as_view(),
        name="login"
        ),
    path(
        "logout/",
        logout_view,
        name="logout",
    ),
    path(
        "register/",
        register,
        name="register",
    ),
]
