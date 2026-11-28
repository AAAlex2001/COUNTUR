# Бот поддержки Countur

Код бота находится в `support-bot/app`, зависимости — в `support-bot/requirements.txt`. Docker Compose собирает образ из `support-bot/Dockerfile` и запускает отдельный сервис `support-bot` в режиме long polling. Таблица `telegram_replies` находится в общей PostgreSQL. Её создаёт миграция Alembic `0017` при запуске бэкенда.

## Запуск

При первой настройке скопируйте корневой `.env.example` в `.env`. В этом файле рядом с `docker-compose.yml` задайте `TELEGRAM_BOT_TOKEN` и `ADMIN_CHAT_ID`. Для подключения через HTTP-прокси укажите его полный адрес в `TELEGRAM_PROXY_URL`.

```dotenv
TELEGRAM_PROXY_URL=http://username:password@proxy.example:9538
```

Бот использует этот адрес для получения обновлений и отправки сообщений. При пустом значении используется обычное подключение к Telegram.

Compose передаёт боту подключение к базе из настроек сайта. Команда для запуска сайта и бота из корня проекта:

```sh
docker compose up -d --build
```

## Перенос открытых заявок

Если покупатели уже писали в прежнюю версию бота, остановите её и укажите абсолютный путь к её файлу базы на машине с Docker. Архив должен содержать таблицу `pending_replies`. После сборки образа запустите:

```sh
docker compose run --rm \
  --volume "/path/to/support_requests.sqlite3:/old/support_requests.sqlite3:ro" \
  support-bot python -m scripts.import_telegram_replies /old/support_requests.sqlite3
```

Импорт сохраняет номера заявок из кнопок «Ответить». Файл открывается для чтения. Повторный запуск пропускает ранее перенесённые и закрытые заявки.
