from django.conf import settings
from django.db import models


class Receipt(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="receipts",
        verbose_name="所有者",
    )

    class Category(models.TextChoices):
        FOOD = "food", "食費"
        DAILY_GOODS = "daily_goods", "日用品・雑費"
        TRANSPORTATION = "transportation", "交通費"
        UTILITIES = "utilities", "光熱費"
        COMMUNICATION = "communication", "通信費"

    # 店舗名（任意）
    store_name = models.CharField(
        max_length=100,
        blank=True,
        default="",
        verbose_name="店舗名",
    )

    # 購入日（カレンダーから引き継ぐ）
    purchase_date = models.DateField(
        verbose_name="購入日",
    )

    # カテゴリ（登録ボタンから引き継ぐ）
    category = models.CharField(
        max_length=30,
        choices=Category.choices,
        verbose_name="カテゴリ",
    )

    # レシート印字合計金額（円）
    total_amount = models.PositiveIntegerField(
        verbose_name="レシート合計金額",
    )

    # メモ（任意）
    memo = models.TextField(
        blank=True,
        default="",
        verbose_name="メモ",
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="登録日時",
    )

    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name="更新日時",
    )

    class Meta:
        verbose_name = "レシート"
        verbose_name_plural = "レシート"
        ordering = ["-purchase_date", "-id"]

    def __str__(self):
        return f"{self.store_name or '店舗名未入力'} ({self.purchase_date})"
