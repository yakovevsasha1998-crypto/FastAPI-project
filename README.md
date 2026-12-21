# REST API для управления пользователями

`Python 3.11`  `FastAPI`  `Pydantic 2`  `Docker`

Учебный сервис с пятью операциями над профилем. Можно зарегистрировать пользователя, получить список, заменить профиль целиком, обновить одно поле или удалить запись.

[Обработчики запросов](app/main.py) · [Схемы данных](app/schemas.py) · [Сборка образа](Dockerfile)

## Запуск в Docker

```bash
git clone https://github.com/yakovevsasha1998-crypto/FastAPI-project.git
cd FastAPI-project
docker build -t users-api .
docker run --rm -p 127.0.0.1:8000:8000 users-api
```

Откройте [Swagger UI](http://127.0.0.1:8000/docs) или выполните команды ниже во втором терминале. API хранит данные в памяти процесса. После перезапуска список пользователей снова пуст.

## Пример работы

Создадим первого пользователя, изменим только описание и проверим результат по списку.

```bash
curl -X POST http://127.0.0.1:8000/post_register \
  -H 'Content-Type: application/json' \
  -d '{"name":"Alex","age":23,"description":"Python developer"}'

curl -X PATCH http://127.0.0.1:8000/patch/1 \
  -H 'Content-Type: application/json' \
  -d '{"description":"Backend developer"}'

curl http://127.0.0.1:8000/all_users
```

Ожидаемый ответ на последний запрос после чистого запуска

```json
[
  {"id": 1, "name": "Alex", "age": 23, "description": "Backend developer"}
]
```

## Методы API

| Метод | Путь | Действие |
| --- | --- | --- |
| POST | `/post_register` | Зарегистрировать пользователя |
| GET | `/all_users` | Получить список пользователей |
| PUT | `/put_user/{user_id}` | Заменить имя, возраст и описание |
| PATCH | `/patch/{user_id}` | Обновить выбранные поля |
| DELETE | `/delete/{user_id}` | Удалить запись |

## Проверка ошибок

- **400** — при регистрации имя уже занято или пользователю меньше 18 лет при корректной схеме запроса.
- **404** — запись с таким идентификатором отсутствует при изменении или удалении.
- **422** — тело запроса не прошло валидацию. Например, имя при регистрации короче двух символов.
