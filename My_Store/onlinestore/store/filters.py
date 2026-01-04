import django_filters
from .models import Product
from .constants import DEFAULT_MINIMUM_STOCK_THRESHOLD


class ProductFilter(django_filters.FilterSet):
    """Фильтр для товаров с явными параметрами"""

    category = django_filters.NumberFilter(
        field_name='category__id',
        label='Категория',
        lookup_expr='exact'
    )

    min_price = django_filters.NumberFilter(
        field_name='price',
        lookup_expr='gte',
        label='Минимальная цена'
    )

    max_price = django_filters.NumberFilter(
        field_name='price',
        lookup_expr='lte',
        label='Максимальная цена'
    )

    availability = django_filters.ChoiceFilter(
        choices=[
            ('in_stock', 'В наличии'),
            ('out_of_stock', 'Нет в наличии'),
        ],
        method='filter_by_availability',
        label='Наличие'
    )

    class Meta:
        model = Product
        fields = ['category']

    def filter_by_availability(self, queryset, name, value):
        """Фильтрация по наличию"""
        if value == 'in_stock':
            return queryset.filter(stock__gt=DEFAULT_MINIMUM_STOCK_THRESHOLD)
        elif value == 'out_of_stock':
            return queryset.filter(stock__lte=DEFAULT_MINIMUM_STOCK_THRESHOLD)
        return queryset
