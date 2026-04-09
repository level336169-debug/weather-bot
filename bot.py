import os
import logging
import requests
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# Настройка логирования
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Токен бота (получить через @BotFather)
TELEGRAM_BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')

# Поддерживаемые города с координатами
CITIES = {
    'москва': {'name': 'Москва', 'lat': 55.7558, 'lon': 37.6173},
    'мосвка': {'name': 'Москва', 'lat': 55.7558, 'lon': 37.6173},
    'moscow': {'name': 'Москва', 'lat': 55.7558, 'lon': 37.6173},
    'санкт-петербург': {'name': 'Санкт-Петербург', 'lat': 59.9311, 'lon': 30.3609},
    'спб': {'name': 'Санкт-Петербург', 'lat': 59.9311, 'lon': 30.3609},
    'екатеринбург': {'name': 'Екатеринбург', 'lat': 56.8389, 'lon': 60.6057},
    'екб': {'name': 'Екатеринбург', 'lat': 56.8389, 'lon': 60.6057},
    'london': {'name': 'London', 'lat': 51.5074, 'lon': -0.1278},
    'paris': {'name': 'Paris', 'lat': 48.8566, 'lon': 2.3522},
    'berlin': {'name': 'Berlin', 'lat': 52.5200, 'lon': 13.4050},
    'tokyo': {'name': 'Tokyo', 'lat': 35.6762, 'lon': 139.6503},
    'new york': {'name': 'New York', 'lat': 40.7128, 'lon': -74.0060},
    'нью-йорк': {'name': 'New York', 'lat': 40.7128, 'lon': -74.0060},
}

# Перевод погодных кодов
WEATHER_CODES = {
    0: 'Ясно',
    1: 'Малооблачно',
    2: 'Переменная облачность',
    3: 'Пасмурно',
    45: 'Туман',
    48: 'Туман',
    51: 'Морось',
    53: 'Морось',
    55: 'Морось',
    61: 'Дождь',
    63: 'Дождь',
    65: 'Сильный дождь',
    71: 'Снег',
    73: 'Снег',
    75: 'Сильный снег',
    80: 'Ливень',
    81: 'Ливень',
    82: 'Сильный ливень',
    95: 'Гроза',
    96: 'Гроза с градом',
    99: 'Гроза с градом',
}


async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработчик команды /start"""
    await update.message.reply_text(
        'Привет! Я бот погоды. 🌤\n\n'
        'Напиши название города, и я покажу погоду.\n\n'
        'Поддерживаемые города: Москва, СПБ, Екб, London, Paris, Berlin, Tokyo, New York'
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработчик команды /help"""
    await update.message.reply_text(
        '📖 Команды:\n'
        '/start - начать работу\n'
        '/help - помощь\n'
        '/weather <город> - погода\n\n'
        'Просто напиши название города!'
    )


async def weather_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработчик команды /weather"""
    city = ' '.join(context.args).lower().strip()
    
    if not city:
        await update.message.reply_text('Укажи город: /weather Москва')
        return
    
    await send_weather(update, city)


async def send_weather(update: Update, city: str):
    """Отправка погоды"""
    # Нормализация названия города
    city_normalized = city.lower().strip()
    
    # Поиск города
    city_data = None
    for key, data in CITIES.items():
        if key in city_normalized or city_normalized in key:
            city_data = data
            city_name = data['name']
            break
    
    if not city_data:
        await update.message.reply_text(
            f'Город "{city}" не найден. Попробуй: Москва, СПБ, Екб, London, Paris, Berlin, Tokyo, New York'
        )
        return
    
    try:
        # Запрос к Open-Meteo API (бесплатный, без ключа)
        url = f"https://api.open-meteo.com/v1/forecast"
        params = {
            'latitude': city_data['lat'],
            'longitude': city_data['lon'],
            'current': 'temperature_2m,wind_speed_10m,weather_code',
            'timezone': 'auto'
        }
        
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        current = data['current']
        temp = current['temperature_2m']
        wind = current['wind_speed_10m']
        code = current['weather_code']
        weather = WEATHER_CODES.get(code, 'Неизвестно')
        
        # Формирование ответа
        emoji = '☀️' if code == 0 else '⛅' if code <= 3 else '🌧' if code >= 61 else '🌨' if code >= 71 else '⛈'
        
        message = (
            f"{emoji} Погода в {city_name}:\n\n"
            f"🌡 Температура: {temp}°C\n"
            f"💨 Ветер: {wind} км/ч\n"
            f"🌤 Состояние: {weather}"
        )
        
        await update.message.reply_text(message)
        
    except Exception as e:
        logger.error(f"Error fetching weather: {e}")
        await update.message.reply_text('Ошибка получения погоды. Попробуй позже.')


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработчик текстовых сообщений"""
    text = update.message.text.strip()
    
    # Игнорируем команды
    if text.startswith('/'):
        return
    
    await send_weather(update, text)


def main():
    """Запуск бота"""
    if not TELEGRAM_BOT_TOKEN:
        print('Ошибка: TELEGRAM_BOT_TOKEN не установлен!')
        print('Установите токен: export TELEGRAM_BOT_TOKEN="ВАШ_ТОКЕН"')
        return
    
    # Создание приложения
    application = Application.builder().token(TELEGRAM_BOT_TOKEN).build()
    
    # Регистрация обработчиков
    application.add_handler(CommandHandler('start', start_command))
    application.add_handler(CommandHandler('help', help_command))
    application.add_handler(CommandHandler('weather', weather_command))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    # Запуск polling
    print('Бот запущен!')
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == '__main__':
    main()