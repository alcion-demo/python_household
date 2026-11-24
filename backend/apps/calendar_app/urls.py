from django.urls import path

from apps.calendar_app.views.calendar import calendar_view

app_name = "calendar_app"

urlpatterns = [
    path("", calendar_view, name="calendar"),
]
