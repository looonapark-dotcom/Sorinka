import logging
import re
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import BaseFilter
from asyncio import run

# --- НАСТРОЙКИ ---
API_TOKEN = '8237169170:AAGnHB0bR6RofF5jHP9upx7snqpVGOp0PTQ'
# Список запрещенных слов (в нижнем регистре)
STOP_WORDS = ['заработок', 'крипта', 'выплаты', 'подписывайся', 'требуется', 'требуются', 'казино', 'нужны', 'ищу', 'подработка', 'срочно', 'пишите', 'деньги', 'работа']

logging.basicConfig(level=logging.INFO)
bot = Bot(token=API_TOKEN)
dp = Dispatcher()

# Фильтр для поиска ссылок и спам-признаков
class SpamFilter(BaseFilter):
    async def __call__(self, message: types.Message) -> bool:
        text = message.text.lower() if message.text else ""
        
        # 1. Проверка на стоп-слова
        if any(word in text for word in STOP_WORDS):
            return True
        
        # 2. Проверка на ссылки (HTTP/HTTPS или t.me)
        if re.search(r'(https?://|t\.me/|@\w+)', text):
            return True
            
        # 3. Проверка на арабскую вязь (часто используется в спам-рассылках)
        if re.search(r'[\u0600-\u06FF]', text):
            return True

        return False

@dp.message(SpamFilter())
async def handle_spam(message: types.Message):
    # Получаем информацию о пользователе в этом чате
    member = await message.chat.get_member(message.from_user.id)
    
    # Если пользователь — админ или создатель, ничего не делаем
    if member.status in ["administrator", "creator"]:
        return 

    try:
        await message.delete()
    except Exception as e:
        logging.error(f"Ошибка при удалении: {e}")

async def main():
    print("Бот запущен...")
    await dp.start_polling(bot)

if __name__ == '__main__':
    run(main())
