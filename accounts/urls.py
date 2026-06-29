from django.urls import path
from . import views


app_name = "accounts"
urlpatterns = [
    path("signup/", views.UserRegistrationView.as_view(), name="registration"),
    path("login/", views.UserLoginView.as_view(), name="login"),
    path("logout/", views.UserLogoutView.as_view(), name="logout"),
]