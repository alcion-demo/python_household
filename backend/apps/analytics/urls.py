from django.urls import path
from apps.analytics.views.dashboard import dashboard

app_name = "analytics"

urlpatterns = [
    path("", dashboard, name="dashboard"),
]
