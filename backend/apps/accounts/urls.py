from django.urls import path
from apps.accounts.views.login import CustomLoginView

urlpatterns = [
    path("login/", CustomLoginView.as_view(), name="login"),
]
