# Weather Bot

Простой Telegram-бот с прогнозом погоды.

## Возможности

- Показывает текущую погоду в городе
- Использует бесплатный API Open-Meteo (не требует API ключа)
- Поддерживает города: Москва, Санкт-Петербург, Екатеринбург, London, Paris, Berlin, Tokyo, New York

## Установка

### Вариант 1: Docker (рекомендуется)

```bash
# 1. Клонируйте репозиторий
git clone https://github.com/level336169-debug/weather-bot.git
cd weather-bot

# 2. Создайте .env файл
cp .env.example .env
# Отредактируйте .env и вставьте токен бота

# 3. Запустите
docker-compose up -d
```

### Вариант 2: Локально

```bash
git clone https://github.com/level336169-debug/weather-bot.git
cd weather-bot
pip install -r requirements.txt
export TELEGRAM_BOT_TOKEN="ВАШ_ТОКЕН"
python bot.py
```

## Команды

- `/start` - начать работу
- `/help` - помощь
- `/weather <город>` - погода
- Просто напишите название города

## Использование

```
/user: Москва
/bot: 🌤 Погода в Москве:
      Температура: 15°C
      Ветер: 10 км/ч
      Состояние: Облачно
```

## Docker

- `docker-compose up -d` — запуск
- `docker-compose logs -f` — логи
- `docker-compose down` — остановка