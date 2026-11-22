from django.db import models
from django.core.validators import MinValueValidator

from .receipt import Receipt


class ReceiptItem(models.Model):

    receipt = models.ForeignKey(
        Receipt,
        on_delete=models.CASCADE,
        related_name="items",
        verbose_name="レシート",
    )

    product_name = models.CharField(
        max_length=200,
        verbose_name="商品名",
    )

    quantity = models.PositiveIntegerField(
        default=1,
        validators=[MinValueValidator(1)],
        verbose_name="数量",
    )

    unit_price = models.PositiveIntegerField(
        verbose_name="単価（円）",
    )

    class Meta:
        verbose_name = "商品明細"
        verbose_name_plural = "商品明細"
        ordering = ["id"]

    def __str__(self):
        return self.product_name

    @property
    def subtotal(self):
        return self.quantity * self.unit_price
