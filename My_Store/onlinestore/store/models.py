from django.db import models
from django.utils.translation import gettext_lazy as _
from .constants import DEFAULT_MINIMUM_STOCK_THRESHOLD


class Category(models.Model):
    name = models.CharField(
        max_length=100,
        verbose_name=_("Категория")
    )

    class Meta:
        verbose_name = _("Категория")
        verbose_name_plural = _("Категории")
        ordering = ['name']

    def __str__(self):
        return self.name

    @property
    def available_products_count(self):
        """Количество доступных товаров в категории"""
        return self.product_set.filter(stock__gt=DEFAULT_MINIMUM_STOCK_THRESHOLD).count()


class Product(models.Model):
    name = models.CharField(
        max_length=100,
        verbose_name=_("Название товара")
    )
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name=_("Цена")
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        verbose_name=_("Категория")
    )
    stock = models.IntegerField(
        default=0,
        verbose_name=_("Количество на складе")
    )

    class Meta:
        verbose_name = _("Товар")
        verbose_name_plural = _("Товары")
        ordering = ['-id']

    def __str__(self):
        return self.name

    def is_available(self):
        """Проверка наличия товара"""
        return self.stock > DEFAULT_MINIMUM_STOCK_THRESHOLD

    # Правильное использование для админки Django
    is_available.boolean = True  # Отображать как чекбокс в админке
    is_available.short_description = _("В наличии")  # Заголовок колонки в админке

    @property
    def availability_status(self):
        """Статус наличия товара для отображения в UI"""
        if self.is_available():
            return "В наличии"
        return "Нет в наличии"