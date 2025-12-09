# Diplom_2
# API-тесты сервиса Stellar Burgers

Этот проект содержит автоматизированные тесты для учебного API **Stellar Burgers**, расположенного по адресу:  
`https://stellarburgers.education-services.ru/api`

Тесты написаны на **Python + Pytest**, с использованием **Requests** и генерации отчётов **Allure**.

## Функциональность, покрытая тестами

Тестами покрыты следующие эндпоинты:

### Авторизация и регистрация
- Регистрация нового уникального пользователя  
- Регистрация существующего пользователя  
- Регистрация без обязательных полей  
- Авторизация существующего пользователя  
- Авторизация с неверными данными  

### Создание заказа
- Создание заказа с авторизацией  
- Создание заказа без авторизации 
- Создание заказа с ингредиентами  
- Создание заказа без ингредиентов  
- Создание заказа с неверным хешем ингредиента  

## Структура проекта

Diplom_2/
│
├── api_client.py
├── conftest.py
├── data.py
├── helpers.py
├── README.md
├── requirements.txt

└── tests/
├── test_user_creation.py
├── test_user_login.py
└── test_create_order.py

## Создание виртуального окружения
python -m venv venv
source venv/bin/activate     # macOS / Linux
venv\Scripts\activate        # Windows

## Установка зависимостей
pip install -r requirements.txt

## Запуск всех тестов:
pytest -s -v

## Генерация отчёта Allure
Выполнить тесты и собрать результаты:
pytest --alluredir=allure_results

Открыть отчёт:
allure serve allure_results
