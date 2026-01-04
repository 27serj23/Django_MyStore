javascript
// Основные функции интерфейса
document.addEventListener('DOMContentLoaded', function() {
    console.log('TechStore: Инициализация приложения...');
    initAddToCartButtons();
    initFilters();
    initNotifications();
});

// Инициализация кнопок "Добавить в корзину"
function initAddToCartButtons() {
    const addToCartButtons = document.querySelectorAll('.add-to-cart');
    console.log(`Найдено кнопок "В корзину": ${addToCartButtons.length}`);

    addToCartButtons.forEach(button => {
        // Сохраняем оригинальный HTML кнопки
        button.dataset.originalHtml = button.innerHTML;
        button.dataset.originalClass = button.className;

        button.addEventListener('click', function(e) {
            e.preventDefault();
            const productId = this.dataset.productId;
            const productName = this.dataset.productName;

            if (!productId || !productName) {
                console.error('Ошибка: отсутствуют данные о товаре', this);
                showNotification('Ошибка: не удалось добавить товар в корзину', 'danger');
                return;
            }

            console.log(`Добавление в корзину: ${productName} (ID: ${productId})`);
            addToCart(productId, productName, this);
        });
    });
}

// Функция добавления в корзину
function addToCart(productId, productName, buttonElement) {
    try {
        // 1. Показываем уведомление
        showNotification(`Товар "${productName}" добавлен в корзину!`, 'success');

        // 2. Обновляем внешний вид кнопки
        if (buttonElement) {
            buttonElement.innerHTML = '<i class="fas fa-check"></i> Добавлено';
            buttonElement.classList.remove('btn-primary', 'btn-success', 'btn-outline-primary');
            buttonElement.classList.add('btn-secondary');
            buttonElement.disabled = true;

            // Восстанавливаем через 2 секунды
            setTimeout(() => {
                if (buttonElement.dataset.originalHtml) {
                    buttonElement.innerHTML = buttonElement.dataset.originalHtml;
                }
                buttonElement.className = buttonElement.dataset.originalClass;
                buttonElement.disabled = false;
            }, 2000);
        }

        // 3. Обновляем счетчик корзины
        updateCartCounter();

    } catch (error) {
        console.error('Ошибка при добавлении в корзину:', error);
        showNotification('Произошла ошибка при добавлении товара', 'danger');
    }
}

// Симуляция AJAX запроса (для демонстрации)
function simulateAjaxRequest(productId) {
    console.log('Отправка запроса на сервер для товара:', productId);

}

// Инициализация фильтров
function initFilters() {
    const filterSelects = document.querySelectorAll('.product-filters select, .form-select');

    filterSelects.forEach(select => {
        select.addEventListener('change', function() {
            console.log('Изменен фильтр:', this.value);

            showNotification('Фильтры применены', 'info');
        });
    });
}

// Показ уведомлений
function initNotifications() {
    console.log('Система уведомлений инициализирована');
}

// Обновление счетчика корзины
function updateCartCounter() {
    const cartCounter = document.querySelector('.cart-counter');

    if (cartCounter) {
        let currentCount = parseInt(cartCounter.textContent) || 0;
        cartCounter.textContent = currentCount + 1;
        cartCounter.style.display = 'inline-block';

        // Анимация добавления
        cartCounter.style.transform = 'scale(1.3)';
        setTimeout(() => {
            cartCounter.style.transform = 'scale(1)';
        }, 300);
    }
}

// Показать уведомление
function showNotification(message, type = 'info') {
    // Создаем элемент уведомления
    const alertDiv = document.createElement('div');
    alertDiv.className = `alert alert-${type} alert-dismissible fade show position-fixed`;
    alertDiv.style.cssText = `
        top: 20px;
        right: 20px;
        z-index: 1050;
        min-width: 300px;
        max-width: 400px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        animation: slideIn 0.3s ease-out;
    `;

    // Иконка в зависимости от типа
    let icon = 'info-circle';
    if (type === 'success') icon = 'check-circle';
    if (type === 'danger') icon = 'exclamation-circle';
    if (type === 'warning') icon = 'exclamation-triangle';

    alertDiv.innerHTML = `
        <i class="fas fa-${icon} me-2"></i>
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;

    // Добавляем на страницу
    document.body.appendChild(alertDiv);

    // Автоматически скрываем через 5 секунд
    setTimeout(() => {
        if (alertDiv.parentNode) {
            alertDiv.style.animation = 'slideOut 0.3s ease-in';
            setTimeout(() => {
                if (alertDiv.parentNode) {
                    alertDiv.remove();
                }
            }, 300);
        }
    }, 5000);

    // Добавляем CSS анимации
    addNotificationAnimations();
}

// Добавление CSS анимаций для уведомлений
function addNotificationAnimations() {
    if (!document.getElementById('notification-animations')) {
        const style = document.createElement('style');
        style.id = 'notification-animations';
        style.textContent = `
            @keyframes slideIn {
                from {
                    transform: translateX(100%);
                    opacity: 0;
                }
                to {
                    transform: translateX(0);
                    opacity: 1;
                }
            }

            @keyframes slideOut {
                from {
                    transform: translateX(0);
                    opacity: 1;
                }
                to {
                    transform: translateX(100%);
                    opacity: 0;
                }
            }
        `;
        document.head.appendChild(style);
    }
}

// Вспомогательная функция для получения CSRF токена
function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}

// Фильтрация товаров (заглушка для демонстрации)
function filterProducts(filterType, value) {
    console.log(`Фильтрация по ${filterType}: ${value}`);
    // Реализация фильтрации товаров на странице
}

// Открытие модального окна
function openModal(modalId) {
    const modalElement = document.getElementById(modalId);
    if (modalElement) {
        const modal = new bootstrap.Modal(modalElement);
        modal.show();
    } else {
        console.error(`Модальное окно с ID ${modalId} не найдено`);
    }
}

// Закрытие модального окна
function closeModal(modalId) {
    const modalElement = document.getElementById(modalId);
    if (modalElement) {
        const modal = bootstrap.Modal.getInstance(modalElement);
        if (modal) {
            modal.hide();
        }
    }
}

// Инициализация тултипов (если используются)
function initTooltips() {
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
}

// Логирование действий пользователя (для отладки)
function logUserAction(action, details = {}) {
    console.log(`Пользовательское действие: ${action}`, details);
}

// store/static/store/js/main.js
document.addEventListener('DOMContentLoaded', function() {
    // ГАРАНТИРОВАННОЕ ИСПРАВЛЕНИЕ КНОПОК
    fixProductCardButtons();

    // Остальные функции...
});

function fixProductCardButtons() {
    // Принудительно показываем все кнопки в карточках товаров
    const productCards = document.querySelectorAll('.product-card');

    productCards.forEach(card => {
        // Находим все кнопки в карточке
        const buttons = card.querySelectorAll('a.btn, button.btn, .btn-details, .btn-cart');

        // Принудительно устанавливаем стили
        buttons.forEach(btn => {
            btn.style.display = 'block';
            btn.style.visibility = 'visible';
            btn.style.opacity = '1';
            btn.style.width = '100%';
            btn.style.marginBottom = '8px';
        });

        // Находим контейнер кнопок и тоже делаем его видимым
        const buttonContainer = card.querySelector('.mt-3, .product-buttons');
        if (buttonContainer) {
            buttonContainer.style.display = 'block';
            buttonContainer.style.visibility = 'visible';
            buttonContainer.style.opacity = '1';
        }
    });
}

// Остальные функции...