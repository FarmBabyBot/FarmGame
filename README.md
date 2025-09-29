# 🌱 Telegram Farm Bot

Ферма-бот для Telegram с SQLite, написанный на Python + aiogram + FastAPI.  
Разворачивается бесплатно на [Koyeb](https://www.koyeb.com).

## 🚀 Деплой на Koyeb

1. Создай новый репозиторий на GitHub и загрузи файлы (`main.py`, `requirements.txt`, `Dockerfile`, `README.md`)
2. В Koyeb создай новый сервис (**Create Web Service**) и подключи свой репозиторий
3. В переменные окружения добавь `BOT_TOKEN=твой_токен`
4. Deploy → сервис доступен по адресу https://имя-сервиса.koyeb.app
5. Настрой webhook:
   ```bash
   curl "https://api.telegram.org/bot<ТОКЕН>/setWebhook?url=https://имя-сервиса.koyeb.app/webhook"
   ```

## 🛠 Команды бота
- `/start` — регистрация
- `/farm` — показать поля и баланс
- `/shop` — магазин семян
- `/daily` — ежедневный бонус

