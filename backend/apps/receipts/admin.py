from django.contrib import admin
from .models import Receipt, ReceiptItem


class ReceiptItemInline(admin.TabularInline):
    model = ReceiptItem
    extra = 1


@admin.register(Receipt)
class ReceiptAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "purchase_date",
        "store_name",
        "category",
        "total_amount",
    )
    list_filter = ("category", "purchase_date")
    search_fields = ("store_name", "memo")
    inlines = [ReceiptItemInline]


@admin.register(ReceiptItem)
class ReceiptItemAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "product_name",
        "quantity",
        "unit_price",
        "receipt",
    )
    search_fields = ("product_name",)
