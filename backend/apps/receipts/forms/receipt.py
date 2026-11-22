from django import forms
from django.forms import inlineformset_factory
from django.forms import BaseInlineFormSet

from apps.receipts.models import Receipt, ReceiptItem


class ReceiptForm(forms.ModelForm):

    class Meta:
        model = Receipt
        fields = [
            "store_name",
            "total_amount",
            "memo",
        ]

        labels = {
            "store_name": "店舗名",
            "total_amount": "レシート印字合計金額（円）",
            "memo": "メモ",
        }

        widgets = {
            "store_name": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "例：スーパー〇〇",
                }
            ),
            "total_amount": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "例：1580",
                    "min": "0",
                }
            ),
            "memo": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "placeholder": "メモ（任意）",
                    "rows": 3,
                }
            ),
        }


class BaseReceiptItemFormSet(BaseInlineFormSet):

    def _construct_form(self, i, **kwargs):
        form = super()._construct_form(i, **kwargs)

        # 表示される明細行はすべて入力必須
        form.empty_permitted = False

        return form

    def clean(self):
        super().clean()

        active_items = 0

        for form in self.forms:

            # 削除対象は無視
            if form.cleaned_data.get("DELETE", False):
                continue

            # 削除されていない行をカウント
            active_items += 1

        # 全行削除は禁止
        if active_items == 0:
            raise forms.ValidationError("商品明細を1件以上入力してください。")


ReceiptItemFormSet = inlineformset_factory(
    Receipt,
    ReceiptItem,
    formset=BaseReceiptItemFormSet,
    fields=[
        "product_name",
        "quantity",
        "unit_price",
    ],
    extra=1,
    can_delete=True,
    min_num=0,
    validate_min=False,
    widgets={
        "product_name": forms.TextInput(
            attrs={
                "class": "form-control",
                "placeholder": "商品名",
            }
        ),
        "quantity": forms.NumberInput(
            attrs={
                "class": "form-control",
                "min": "1",
                "step": "1",
            }
        ),
        "unit_price": forms.NumberInput(
            attrs={
                "class": "form-control",
                "min": "0",
            }
        ),
    },
)

ReceiptItemEditFormSet = inlineformset_factory(
    Receipt,
    ReceiptItem,
    formset=BaseReceiptItemFormSet,
    fields=[
        "product_name",
        "quantity",
        "unit_price",
    ],
    extra=0,  # 編集時は空行を追加しない
    can_delete=True,
    min_num=0,
    validate_min=False,
    widgets={
        "product_name": forms.TextInput(
            attrs={
                "class": "form-control",
                "placeholder": "商品名",
            }
        ),
        "quantity": forms.NumberInput(
            attrs={
                "class": "form-control",
                "min": "1",
                "step": "1",
            }
        ),
        "unit_price": forms.NumberInput(
            attrs={
                "class": "form-control",
                "min": "0",
            }
        ),
    },
)
