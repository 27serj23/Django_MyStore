from django.db.models import Count, Q
from .models import Product, Category
from .exceptions import ProductNotFound, CategoryServiceError, ProductServiceError
from .constants import DEFAULT_MINIMUM_STOCK_THRESHOLD


def get_featured_products(limit=6, stock_threshold=None):
    """Получить популярные товары для главной страницы"""
    if stock_threshold is None:
        stock_threshold = DEFAULT_MINIMUM_STOCK_THRESHOLD

    try:
        return Product.objects.select_related('category').filter(
            stock__gt=stock_threshold
        )[:limit]
    except Exception as e:
        raise ProductServiceError(f"Ошибка при получении популярных товаров: {str(e)}")


def get_all_products():
    """Получить все товары"""
    try:
        return Product.objects.select_related('category').all()
    except Exception as e:
        raise ProductServiceError(f"Ошибка при получении всех товаров: {str(e)}")


def get_product_by_id(product_id):
    """Получить товар по ID"""
    try:
        return Product.objects.select_related('category').get(id=product_id)
    except Product.DoesNotExist:
        raise ProductNotFound(f"Товар с ID {product_id} не найден")
    except Exception as e:
        raise ProductServiceError(f"Ошибка при получении товара {product_id}: {str(e)}")


def get_categories_with_product_count(stock_threshold=None):
    """Получить категории с количеством товаров"""
    if stock_threshold is None:
        stock_threshold = DEFAULT_MINIMUM_STOCK_THRESHOLD

    try:
        # ВОЗВРАЩАЕМ QuerySet, а не выполняем его
        return Category.objects.annotate(
            product_count=Count(
                'product',
                filter=Q(product__stock__gt=stock_threshold)
            )
        )
    except Exception as e:
        # В случае ошибки возвращаем пустой QuerySet БЕЗ аннотации
        # Это безопаснее, чем аннотировать с ошибкой
        return Category.objects.none()


def get_navigation_categories(limit=4):
    """Получить категории для навигации"""
    try:
        return Category.objects.all()[:limit]
    except Exception as e:
        raise CategoryServiceError(f"Ошибка при получении категорий для навигации: {str(e)}")


def get_products_by_filter(category_id=None, available_only=False, stock_threshold=None):
    """Получить товары с фильтрацией"""
    if stock_threshold is None:
        stock_threshold = DEFAULT_MINIMUM_STOCK_THRESHOLD

    try:
        queryset = Product.objects.select_related('category')

        if available_only:
            queryset = queryset.filter(stock__gt=stock_threshold)

        if category_id:
            queryset = queryset.filter(category_id=category_id)

        return queryset
    except Exception as e:
        raise ProductServiceError(f"Ошибка при фильтрации товаров: {str(e)}")


def get_available_products(stock_threshold=None):
    """Получить только товары в наличии"""
    if stock_threshold is None:
        stock_threshold = DEFAULT_MINIMUM_STOCK_THRESHOLD

    try:
        return Product.objects.select_related('category').filter(stock__gt=stock_threshold)
    except Exception as e:
        raise ProductServiceError(f"Ошибка при получении доступных товаров: {str(e)}")