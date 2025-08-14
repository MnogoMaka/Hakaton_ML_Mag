# message_collector.py
import asyncio
from telethon import TelegramClient
import csv
from config import API_ID, API_HASH, PHONE_NUMBER

# Конфигурация
CHANNELS_FILE = 'links.txt'
OUTPUT_CSV = 'personal_life_messages.csv'
POSTS_LIMIT = 500  # Лимит сообщений на канал
TIMEOUT = 60

async def save_message(writer, message):
    """Сохраняем сообщение в CSV"""
    try:
        if message.text:  # Сохраняем только сообщения с текстом
            writer.writerow([
                message.text.replace('\n', ' '),  # Текст сообщения
                "личная жизнь"  # Метка
            ])
    except Exception as e:
        print(f"Ошибка сохранения сообщения: {str(e)}")

async def parse_channel(client, writer, channel_url):
    """Парсим один канал"""
    try:
        print(f"Собираем сообщения из: {channel_url}")
        entity = await client.get_entity(channel_url)
        
        async for message in client.iter_messages(entity, limit=POSTS_LIMIT):
            await save_message(writer, message)
            
    except Exception as e:
        print(f"Ошибка парсинга канала {channel_url}: {str(e)}")

async def main():
    """Основная функция"""
    with open(CHANNELS_FILE, 'r', encoding='utf-8') as f:
        channels = [line.strip() for line in f if line.strip()]

    async with TelegramClient('session_name', API_ID, API_HASH, timeout=TIMEOUT) as client:
        await client.start(PHONE_NUMBER)
        
        with open(OUTPUT_CSV, 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.writer(csvfile)
            # Заголовки столбцов
            writer.writerow(['text', 'label'])
            
            for channel in channels:
                await parse_channel(client, writer, channel)

    print(f"\nСбор данных завершен. Сохранено в {OUTPUT_CSV}")

if __name__ == '__main__':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nРабота прервана пользователем")
    except Exception as e:
        print(f"Критическая ошибка: {str(e)}")