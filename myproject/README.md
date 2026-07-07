# Employees and Workplaces

Django + DRF проект с Swagger‑документацией, открытым CORS, JWT‑авторизацией и запуском через Docker Compose.

## Возможности

- Swagger UI и OpenAPI‑схема.
- ReDoc для документации API.
- Открытый CORS для API.
- JWT‑авторизация через `djangorestframework-simplejwt`.
- PostgreSQL в Docker.
- Быстрый запуск через `docker-compose up`.

## Стек

- Django 4.2+
- Django REST Framework
- `drf-yasg`
- `django-cors-headers`
- `djangorestframework-simplejwt`
- `django-ckeditor`
- `django-cleanup`
- `django-filter`
- Pillow
- PostgreSQL
- Docker / Docker Compose

## Контент проекта (ключевые файлы)

- `docker-compose.yml`: конфигурация для `db` (PostgreSQL) и `web` (Django).
- `Dockerfile`: сборка образа Django‑приложения.
- `myproject/settings.py`: настройки Django (CORS, DRF, JWT, БД).
- `myproject/urls.py`: маршрутизация, Swagger UI/JSON и ReDoc.
- `myproject/schema.py`: OpenAPI/Swagger конфигурация.
- `employees` и `workplaces`: модели, сериализаторы, представления и маршруты.
- `templates/` и `static/`: шаблоны и статические файлы (CSS, изображения).
- `README.md`: этот файл.

## Установка и требования

- Требуется Docker и Docker Compose.
- В проекте используется Python 3.12 (в образе Docker).
- База данных: PostgreSQL (в контейнере).

## Установка через Docker Compose

### 1. Запуск инфраструктуры

```bash
docker-compose up --build
```

Дождитесь, пока будут запущены оба сервиса (`db` и `web`).

### 2. Применение миграций

В новом терминале:

```bash
docker-compose exec web python manage.py migrate
```

### 3. Создание суперпользователя (по желанию)

```bash
docker-compose exec web python manage.py createsuperuser
```

### 4. Доступ к API и документация

- Swagger UI: http://localhost:8000/swagger/
- OpenAPI схема: http://localhost:8000/swagger.json
- ReDoc: http://localhost:8000/redoc/
- Главная страница: http://localhost:8000/

### 5. Остановка сервисов

```bash
docker-compose down
```

## Порядок запуска приложения (пошагово)

1. **Запуск инфраструктуры**
   - Выполните:
     ```bash
     docker-compose up --build
     ```
   - Дождитесь, пока будут запущены контейнеры `db` и `web`.

2. **Применение миграций**
   - В новом терминале:
     ```bash
     docker-compose exec web python manage.py migrate
     ```

3. **Проверка работоспособности Swagger**
   - Откройте: http://localhost:8000/swagger/
   - Разверните разделы `auth`, `employees` и `workplaces`, попробуйте тестировать эндпоинты напрямую через Swagger UI:
     - `auth/jwt/` — получить access и refresh
     - `auth/jwt/refresh/` — обновление access по refresh
     - API сотрудников (`/api/employees/` и детали)
     - API рабочих мест (`/api/workplaces/` и движение)

4. **Проверка CORS**
   - Попробуйте выполнить запрос из браузера к API с другого источника (например, инициализируйте простую страницу на другом порту, сделайте `fetch` к API).
   - Ответ должен включать заголовки CORS (например, `Access-Control-Allow-Origin: *`), что подтверждает открытую политику.

5. **Проверка статики и медиа**
   - Убедитесь, что стили CSS и изображения корректно загружаются на страницах админки и списках сотрудников.
   - В продакшене/контейнерах можно проверить через браузер, что стили применяются, а изображения отображаются.

6. **Документация**
   - В разделе `/swagger/` проверьте:
     - Наличие путей: `/auth/jwt/`, `/auth/jwt/refresh/`, `/auth/login/`, `/auth/refresh/` и API сотрудников/рабочих мест.
     - Примеры запросов и ответов.
     - Модели и поля (`username`, `password`, `access`, `refresh` и т.д.).

## API

### Employees

- `GET /api/employees/`
- `GET /api/employees/<id>/`
- `POST /api/employees/`
- `PUT /api/employees/<id>/`
- `PATCH /api/employees/<id>/`
- `DELETE /api/employees/<id>/`

### Workplaces

- `GET /api/workplaces/`
- `GET /api/workplaces/<id>/`
- `POST /api/workplaces/<id>/move/`

### JWT

- `POST /api/auth/login/`
- `POST /api/auth/refresh/`
- `POST /api/auth/jwt/`
- `POST /api/auth/jwt/refresh/`

## Примеры curl‑запросов (для тестирования JWT)

### Получение токенов

```bash
curl -X POST http://localhost:8000/api/auth/jwt/
  -H "Content-Type: application/json"
  -d '{"username": "admin", "password": "5555ffff"}'
```

### Обновление токена

```bash
curl -X POST http://localhost:8000/api/auth/jwt/refresh/
  -H "Content-Type: application/json"
  -d '{"refresh": "<refresh_token>"}'
```

### Доступ к защищённому ресурсу

```bash
curl -X GET http://localhost:8000/api/employees/
  -H "Authorization: Bearer <access_token>"
```

## Настройки

- CORS открыт для всех origin: `CORS_ALLOW_ALL_ORIGINS = True`
- Swagger подключён через `drf-yasg`
- JWT подключён через `djangorestframework-simplejwt`
- Для Docker используется PostgreSQL