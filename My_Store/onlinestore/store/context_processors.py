from .constants import (
    DEFAULT_FEATURED_PRODUCTS_COUNT,
    DEFAULT_CATEGORIES_IN_NAVIGATION,
    DEFAULT_MINIMUM_STOCK_THRESHOLD
)


def store_settings(request):
    """Глобальные настройки магазина для всех шаблонов"""
    return {
        'store_name': 'TechStore',
        'default_featured_count': DEFAULT_FEATURED_PRODUCTS_COUNT,
        'default_nav_categories': DEFAULT_CATEGORIES_IN_NAVIGATION,
        'default_minimum_stock_threshold': DEFAULT_MINIMUM_STOCK_THRESHOLD,
    }
