from django.urls import path

from apps.receipts.views.create import receipt_create
from apps.receipts.views.add_item import receipt_item_add
from apps.receipts.views.list import receipt_list
from apps.receipts.views.edit import receipt_edit
from apps.receipts.views.delete import receipt_delete

app_name = "receipts"

urlpatterns = [
    path("create/", receipt_create, name="create"),
    path("items/add/", receipt_item_add, name="item_add"),
    path(
        "date/<str:purchase_date>/",
        receipt_list,
        name="list",
    ),
    path("<int:receipt_id>/edit/", receipt_edit, name="edit"),
    path(
        "<int:receipt_id>/delete/",
        receipt_delete,
        name="delete",
    ),
]
