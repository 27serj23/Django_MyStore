from django.shortcuts import render
from django.http import Http404
from .services import (
    get_featured_products,
    get_available_products,
    get_product_by_id,
    get_navigation_categories,
    get_categories_with_product_count,
    get_products_by_filter
)
from .exceptions import ProductNotFound, ProductServiceError, CategoryServiceError
from .constants import DEFAULT_FEATURED_PRODUCTS_COUNT, DEFAULT_CATEGORIES_IN_NAVIGATION
import logging

# Настраиваем логгер
logger = logging.getLogger(__name__)


def product_list(request):
    """Список всех товаров с фильтрацией"""
    try:
        # Получаем параметры фильтрации из запроса
        category_id = request.GET.get('category')
        availability = request.GET.get('availability')

        # Определяем параметры для фильтрации
        available_only = (availability == 'in_stock')
        out_of_stock_only = (availability == 'out_of_stock')

        # Применяем фильтры с помощью сервиса
        products = get_products_by_filter(
            category_id=category_id,
            available_only=available_only
        )

        # Дополнительная фильтрация для товаров не в наличии
        if out_of_stock_only:
            products = products.filter(stock__lte=0)

        # Получаем категории для фильтров
        categories = get_categories_with_product_count()

    except ProductServiceError as e:
        # Логируем ошибку
        logger.error(f"Ошибка ProductServiceError в product_list: {e}")
        # Для пользователей показываем пустой список
        products = []
        categories = []
    except CategoryServiceError as e:
        logger.error(f"Ошибка CategoryServiceError в product_list: {e}")
        products = []
        categories = []
    except Exception as e:
        logger.error(f"Неизвестная ошибка в product_list: {e}")
        products = []
        categories = []

    context = {
        'products': products,
        'categories': categories,
    }
    return render(request, 'store/product_list.html', context)


def product_detail(request, product_id):
    """Детальная информация о товаре"""
    try:
        product = get_product_by_id(product_id)
    except ProductNotFound:
        # Используем стандартный механизм Django для 404 ошибок
        raise Http404(f"Товар с ID {product_id} не найден")
    except ProductServiceError as e:
        # Логируем ошибку
        logger.error(f"Ошибка ProductServiceError при получении товара {product_id}: {e}")
        # Показываем страницу ошибки
        return render(request, 'store/error.html', {
            'message': 'Произошла ошибка при загрузке товара. Пожалуйста, попробуйте позже.'
        }, status=500)
    except Exception as e:
        logger.error(f"Неизвестная ошибка в product_detail для товара {product_id}: {e}")
        return render(request, 'store/error.html', {
            'message': 'Произошла непредвиденная ошибка.'
        }, status=500)

    context = {
        'product': product,
    }
    return render(request, 'store/product_detail.html', context)


def home(request):
    """Главная страница магазина"""
    try:
        # Используем константы по умолчанию, но можно передать другие значения
        products = get_featured_products(limit=DEFAULT_FEATURED_PRODUCTS_COUNT)
        categories = get_navigation_categories(limit=DEFAULT_CATEGORIES_IN_NAVIGATION)
    except ProductServiceError as e:
        logger.error(f"Ошибка ProductServiceError в home: {e}")
        products = []
        categories = []
    except CategoryServiceError as e:
        logger.error(f"Ошибка CategoryServiceError в home: {e}")
        products = []
        categories = []
    except Exception as e:
        logger.error(f"Неизвестная ошибка в home: {e}")
        products = []
        categories = []

    context = {
        'products': products,
        'categories': categories,
    }
    return render(request, 'store/home.html', context)


# Обработчики ошибок для проекта
def page_not_found(request, exception):
    """Обработчик 404 ошибки"""
    logger.warning(f"Страница не найдена: {request.path}, исключение: {exception}")
    return render(request, 'store/404.html', status=404)


def server_error(request):
    """Обработчик 500 ошибки"""
    logger.error("Внутренняя ошибка сервера")
    return render(request, 'store/500.html', status=500)
