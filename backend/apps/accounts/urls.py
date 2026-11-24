from django.urls import path

from apps.accounts.views.login import CustomLoginView
from apps.accounts.views.signup import signup

urlpatterns = [
    path("login/", CustomLoginView.as_view(), name="login"),
    path("signup/", signup, name="signup"),
]
