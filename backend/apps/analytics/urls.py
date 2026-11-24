from django.urls import path

from apps.analytics.views.dashboard import dashboard
from apps.analytics.views.excel_export import export_excel

app_name = "analytics"

urlpatterns = [
    path("", dashboard, name="dashboard"),
    path("export/excel/", export_excel, name="export_excel"),
]
