# Weather Bot

Простой Telegram-бот с прогнозом погоды.

## Возможности

- Показывает текущую погоду в городе
- Использует бесплатный API Open-Meteo (не требует API ключа)
- Поддерживает города: Москва, Санкт-Петербург, Екатеринбург, London, Paris, Berlin, Tokyo, New York

## Установка

1. Клонируйте репозиторий:
```bash
git clone https://github.com/level336169-debug/weather-bot.git
cd weather-bot
```

2. Установите зависимости:
```bash
pip install -r requirements.txt
```

3. Создайте бота через @BotFather и получите токен

4. Запустите бота:
```bash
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