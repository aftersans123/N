from django.urls import path
from django.contrib.auth.views import LogoutView
from .views import UserLoginView, register_view, profile_view

urlpatterns = [
    path("login/", UserLoginView.as_view(), name="login"),
    path("logout/", LogoutView.as_view(next_page="login"), name="logout"),
    path("register/", register_view, name="register"),
    path("profile/", profile_view, name="profile"),
]
