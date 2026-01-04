class ProductNotFound(Exception):
    """Исключение, когда товар не найден"""
    pass

class CategoryNotFound(Exception):
    """Исключение, когда категория не найдена"""
    pass

class ProductServiceError(Exception):
    """Общее исключение для ошибок сервиса продуктов"""
    pass

class CategoryServiceError(Exception):  # ИСПРАВЛЕНА ОПЕЧАТКА: CategoryServiseError → CategoryServiceError
    """Общее исключение для ошибок сервиса категорий"""
    pass