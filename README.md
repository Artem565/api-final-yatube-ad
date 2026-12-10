# API Yatube

API социальной сети для публикаций, сообществ, комментариев и подписок. Читать публикации, сообщества и комментарии можно без регистрации. Авторизованные пользователи могут создавать публикации и комментарии, редактировать свои записи и подписываться на других авторов. Для входа используется JWT.

## Установка и запуск

Клонируйте репозиторий и перейдите в его корневую папку:

```bash
git clone https://github.com/Artem565/api-final-yatube-ad.git
cd api-final-yatube-ad
python -m venv venv
```

Активируйте окружение: `source venv/bin/activate` в Linux/macOS или `venv\Scripts\activate` в Windows. Затем установите зависимости, примените миграции и запустите сервер:

```bash
python -m pip install -r requirements.txt
cd yatube_api
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Пользователи создаются через административную панель `/admin/`; регистрация через API не предусмотрена. Документация доступна по адресу `http://127.0.0.1:8000/redoc/`. Для запуска тестов выполните `pytest` из корневой папки репозитория.

## Примеры запросов

Получите пару токенов, передав имя пользователя и пароль:

```http
POST /api/v1/jwt/create/
Content-Type: application/json

{"username": "ivan", "password": "password"}
```

Передавайте полученный `access` в заголовке `Authorization: Bearer <access>`. Создание публикации:

```http
POST /api/v1/posts/
Authorization: Bearer <access>
Content-Type: application/json

{"text": "Моя первая публикация", "group": 1}
```

Получение подписок и подписка на автора:

```http
GET /api/v1/follow/?search=anna
Authorization: Bearer <access>
```

```http
POST /api/v1/follow/
Authorization: Bearer <access>
Content-Type: application/json

{"following": "anna"}
```

Публикации доступны по `/api/v1/posts/`, сообщества — по `/api/v1/groups/`, комментарии к публикации — по `/api/v1/posts/{post_id}/comments/`. Токен можно обновить через `/api/v1/jwt/refresh/` и проверить через `/api/v1/jwt/verify/`.
