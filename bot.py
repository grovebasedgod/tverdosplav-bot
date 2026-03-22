import telebot
from telebot import types
import time
import logging
import os
import requests

# Настройка логирования
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
TOKEN = '8418089432:AAEScRMqvZX7JGNFjeOq7QiiWPPCWSpMgfM'


logger.info(f"✅ Токен получен. Начинается с: {TOKEN[:10]}...")

# Создаем бота
bot = telebot.TeleBot(TOKEN)

# ========== КАТАЛОГ ТОВАРОВ ==========
catalog = {
        '160mm_soviet': {
        'name': 'Советский штангенциркуль 160мм',
        'description': '🇷🇺 Советский переделанный штангенциркуль 160мм\n\n🔧 Твердосплавные пластины ВК6\n\n💰 Цена зависит от состояния инструмента: от 4000₽ до 5500₽',
        'price': '4000₽ - 5500₽',
        'image': '160mm_soviet.jpg'
    },
    '150mm': {
        'name': 'Штангенциркуль 150мм',
        'description': '✅ НОВЫЙ разметочный штангенциркуль 150мм из нержавеющей стали\n\n',
        'price': '6000₽',
        'image': '150mm.jpg'  # Замени на реальное фото
    },
    '250mm_soviet': {
        'name': 'Советскиe штангенциркули 250мм',
        'description': '🇷🇺 Советскиe штангенциркули 250мм\n\n🔧 Твердосплавные пластины ВК6 BK8',
        'variants': [
            {'condition': 'Отличное состояние', 'price': '8000₽'},
            {'condition': 'Есть потертости', 'price': '7500₽'},
            {'condition': 'Царапины и пятна ржавчины', 'price': '6500₽'}
        ],
        'image': '250mm_soviet.jpg'
    },
    '300mm': {
        'name': 'Новый китайский переделанный штангенциркуль 300мм',
        'description': '🇷🇺 Новый переделанный штангенциркуль 300мм\n\n🔧 Твердосплавные пластины ВК8',
        'price': '5₽',
        'image': '300mm.jpg'
    },
    '250mm_new': {
        'name': ' Штангенциркуль 250мм',
        'description': 'Переделанный штангенциркуль 250мм\n\n🔧 Твердосплавные пластины ВК8 Большого размера',
        'price': 'от 8000 до 10000₽',
        'image': '250mm_new.jpg'
    },
    '300mm_new': {
        'name': 'Китайский переделанный 300мм',
        'description': '🇨🇳 Новый китайский переделанный штангенциркуль 300мм\n\n🔧 Твердосплавные пластины ВК8',
        'price': '5500₽',
        'image': '300mm_new.jpg'
    },
    '350mm': {
        'name': 'Разметочный штангенциркуль 350мм',
        'description': '📏 РАЗМЕТОЧНЫЙ ШТАНГЕНЦИРКУЛЬ 350мм\n\n🔧 Двухсторонние твердосплавные пластины ВК8\n✨ Состояние отличное',
        'price': '9000₽',
        'image': '350mm.jpg'
    },
    '400mm_short': {
        'name': 'Штангенциркуль 400мм',
        'description': '📏 Штангенциркуль 400мм с твердосплавными пластинами ВК8',
        'price': '12000₽',
        'image': '400mm_short.jpg'
    },
    '400mm_long': {
        'name': 'Штангенциркуль 400мм (длинные губки)',
        'description': '📏 РАЗМЕТОЧНЫЙ ШТАНГЕНЦИРКУЛЬ 400мм\n📍 Длинна губок 200мм\n\n🔧 Работа по удлинению и напайке выполнена на заказ',
        'price': 'договорная',
        'image': '400mm_long.jpg'
    },
    '500mm': {
        'name': 'Штангенциркуль 500мм',
        'description': '📏 Штангенциркуль 500мм с твердосплавными пластинами ВК8',
        'price': '14000₽',
        'image': '500mm.jpg'
    },    '800mm': {
        'name': 'Штангенциркуль 800мм',
        'description': '📏 Штангенциркуль 800мм с твердосплавными пластинами ВК8\n\n🔧 Тип: 1-01\n🔧 Код: 1001-001\n🔧 Модель: BS18',
        'price': '18000₽',
        'image': '800mm.jpg'
    },
    '1000mm': {
        'name': 'Штангенциркуль 1000мм',
        'description': '📏 Штангенциркуль 1000мм с твердосплавными пластинами ВК8',
        'price': '20000₽',
        'image': '1000mm.jpg'
    },
    'set': {
        'name': 'Подарочный набор',
        'description': '🎁 НОВЫЙ ПОДАРОЧНЫЙ НАБОР\n\n✅ Новый штангенциркуль 250мм с пластинами ВК8\n✅ Две чертилки из нержавейки с пластинами ВК6\n✅ Надежный пенал-книжка из фанеры, покрытый лаком',
        'price': '20000₽',
        'image': 'set.jpg'
    },
    'scribes': {
        'name': 'Чертилки с твердосплавным наконечником',
        'description': '✍️ ЧЕРТИЛКИ ИЗ НЕРЖАВЕЙКИ С ТВЕРДОСПЛАВНОЙ ПЛАСТИНОЙ ВК6\n\n✅ Наконечник: ВК6\n✅ Материал: нержавеющий пруток\n\n🔧 Возможно изготовление по Вашим размерам',
        'price': 'от 1100₽',
        'image': 'scribes.jpg'
    },
    'pencil_case': {
        'name': 'Пенал для штангенциркуля',
        'description': '📦 ТВЕРДОСПЛАВНЫЙ ИНСТРУМЕНТ ДЛЯ МАСТЕРОВ\n\n🔨 НАДЕЖНЫЙ КРЕПКИЙ ПЕНАЛ\n✅ Покрыт защитным маслом\n✅ Для штангенциркуля',
        'price': '1300₽',
        'image': 'case.jpg'
    }
}

# ========== КОМАНДА СТАРТ ==========
@bot.message_handler(commands=['start'])
def start(message):
    # Создаем клавиатуру
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    
    btn_catalog = types.KeyboardButton('📚 КАТАЛОГ')
    btn_contact = types.KeyboardButton('📞 СВЯЗЬ С ПРОДАВЦОМ')
    btn_social = types.KeyboardButton('🌐 СОЦСЕТИ')
    btn_card = types.KeyboardButton('👤 ВИЗИТНАЯ КАРТОЧКА')
    
    markup.add(btn_catalog, btn_contact, btn_social, btn_card)
    
    # Приветственное сообщение
    welcome_text = (
        "🔧 *Добро пожаловать в мою мастерскую твердосплавного разметочного инструмента!*\n\n"
        "Здесь вы можете приобрести качественные штангенциркули с "
        "твердосплавными (победитовыми) пластинами ВК6 и ВК8.\n\n"
        "💰 Пожалуйста уточняйте цены, стоимость инструмента может меняться.\n\n"

        "👇 Выберите интересующий раздел:"
    )
    
    bot.send_message(message.chat.id, welcome_text, 
                    reply_markup=markup, parse_mode='Markdown')

# ========== ОБРАБОТКА КНОПОК ==========
@bot.message_handler(func=lambda message: True)
def handle_buttons(message):
    chat_id = message.chat.id
    
    if message.text == '📚 КАТАЛОГ':
        show_catalog(chat_id)
        
    elif message.text == '📞 СВЯЗЬ С ПРОДАВЦОМ':
        contact_info = (
            "📞 Связь с продавцом\n\n"
            "👤 Контакты:\n"
            "📱 Telegram: @tverdosplav_instrument\n"
            "📱 WhatsApp: +7 (923) 216-50-86\n"
            "📱 По телефону: +7 (923) 216-50-86\n\n"
            "❗️ Важно: Я часто нахожусь за рулем, поэтому "
            "лучше писать сообщения, я отвечу как только будет возможность!\n\n"
            "✍️ Что писать:\n"
            "1. Какой инструмент интересует\n"
            "2. Ваш город\n"
            "3. Удобный способ связи"
        )
        bot.send_message(chat_id, contact_info, )
        
    elif message.text == '🌐 СОЦСЕТИ':
        social_text = (
            "🌐 *Я в социальных сетях*\n\n"
            "🎬 RuTube: [Твердосплавный разметочный инструмент для мастеров](https://rutube.ru/channel/74164920/)\n"
            "📺 YouTube: [Твердосплавный разметочный инструмент для мастеров](https://youtube.com/channel/UCBjQFP4IN80WzQwI3ujUySQ?si=vfYpHFJLt3KMvvsy)\n\n"
            "Подписывайтесь, чтобы видеть новые поступления!"
        )
        bot.send_message(chat_id, social_text, parse_mode='Markdown')
        
    elif  message.text == '👤 ВИЗИТНАЯ КАРТОЧКА':
        business_card = (
            "👤 *Визитная карточка мастера*\n\n"
            "🔥 Привет! Меня зовут Андрей.\n\n"
            "🛠️ Я занимаюсь переделкой штангенциркулей, любых размеров и производителей.\n"
            "Делаю свою работу качественно и эстетично.\n\n"
            "🔥 Я хорошо изучил процесс пайки, подобрал качественный припой.\n"
            "Многократно проводил тесты на прочность, путем отламывания напаек "
            "от штангенциркулей динамометрическим ключом.\n"
            "✅ Добился отличного результата!\n\n"
            "⚙️ Я использую твердосплавные пластины (победитовые напайки) марок ВК6 и ВК8.\n"
            "Эти пластины применяются в токарном и фрезерном деле.\n"
            "⚖️ Они имеют лучшее соотношение твердости (длительная стойкость острых граней) "
            "и прочности (стойкость к скалыванию).\n\n"
            "✍️ Также изготавливаю чертилки из нержавеющей стали с победитовым наконечником ВК6.\n"
            "📏 Возможно изготовление чертилок по Вашим эскизам.\n\n"
            "🔧 Возможна переделка Ваших штангенциркулей.\n"
            "💰 Стоимость материала и работы — 3500₽ за две пластины.\n\n"
            "📦 Доставка разметочного инструмента по России и в другие страны.\n"
            "🚚 Главное — наличие службы доставки в Вашем регионе."
        )
        bot.send_message(chat_id, business_card, parse_mode='Markdown')
        
    elif message.text == '🔙 НАЗАД В МЕНЮ':
        start(message)
  #  elif message.text.startswith('📏'):
  #     # Обработка выбора конкретного товара из каталога
  #       handle_product_selection(chat_id, message.text)
    
    else:
        # Проверка на вариант товара
        for product_id, product in catalog.items():
            if 'variants' in product:
                for variant in product['variants']:
                    if message.text == f"{variant['condition']} - {variant['price']}":
                        show_product_detail(chat_id, product_id, variant)
                        return

# ========== ФУНКЦИИ КАТАЛОГА ==========
def show_catalog(chat_id):
    """Показывает основное меню каталога"""
    markup = types.InlineKeyboardMarkup(row_width=1)
    
    # Кнопки категорий
    btn_150 = types.InlineKeyboardButton("📏 150мм", callback_data="prod_150mm")
    btn_250_soviet = types.InlineKeyboardButton("📏 250мм", callback_data="cat_soviet_250")
    btn_250_new = types.InlineKeyboardButton("📏 250мм", callback_data="prod_250mm_new")
    btn_300_new = types.InlineKeyboardButton("📏 300мм", callback_data="prod_300mm_new")
    btn_350 = types.InlineKeyboardButton("📏 350мм", callback_data="prod_350mm")
    btn_400 = types.InlineKeyboardButton("📏 400мм", callback_data="cat_400")
    btn_500 = types.InlineKeyboardButton("📏 500мм", callback_data="prod_500mm")
    btn_1000 = types.InlineKeyboardButton("📏 1000мм", callback_data="prod_1000mm")
    btn_scribes = types.InlineKeyboardButton("✍️ Чертилки", callback_data="prod_scribes")
    btn_set = types.InlineKeyboardButton("🎁 Подарочный набор", callback_data="prod_set")
    btn_case = types.InlineKeyboardButton("📦 Пенал", callback_data="prod_pencil_case")
    btn_160_soviet = types.InlineKeyboardButton("📏 160мм", callback_data="prod_160mm_soviet")
    btn_800 = types.InlineKeyboardButton("📏 800мм", callback_data="prod_800mm")
    
    
    btn_back = types.InlineKeyboardButton("🔙 В главное меню", callback_data="back_to_menu")
    
    markup.add(btn_150, btn_250_soviet, btn_250_new, btn_300_new,
               btn_350, btn_160_soviet, btn_400, btn_500, btn_800, btn_1000, btn_scribes, btn_set, btn_case,
               btn_back)
    
    bot.send_message(chat_id, "🛠️ *Предлагаю вам следующие размеры штангенциркулей с напайками:*",
                    reply_markup=markup, parse_mode='Markdown')

def show_soviet_250(chat_id):
    """Показывает варианты советского штангенциркуля 250мм"""
    
    text = (
        "*Советские штангенциркули 250мм*\n\n"
        "🔧 Твердосплавные пластины ВК6/ВК8\n"
        "🇷🇺 Советский переделанный инструмент\n\n"
        "*Варианты состояния:*\n"
        "✅ Отличное состояние - 8000₽\n"
        "📌 Есть потертости - 7500₽\n"
        "📌 Царапины и пятна ржавчины - 6500₽\n\n"
        "❗️ Напайки всегда только новые с хранения!"
    )
    
    # Создаем кнопки для каждого варианта
    markup = types.InlineKeyboardMarkup(row_width=1)
    
    btn_excellent = types.InlineKeyboardButton(
        "✅ Отличное состояние - 8000₽", 
        callback_data="variant_250mm_excellent"
    )
    btn_good = types.InlineKeyboardButton(
        "📌 Есть потертости - 7500₽", 
        callback_data="variant_250mm_good"
    )
    btn_poor = types.InlineKeyboardButton(
        "📌 Царапины и пятна ржавчины - 6500₽", 
        callback_data="variant_250mm_poor"
    )
    btn_back = types.InlineKeyboardButton(
        "🔙 Назад в каталог", 
        callback_data="back_to_catalog"
    )
    
    markup.add(btn_excellent, btn_good, btn_poor, btn_back)
    
    # 👇 ПРАВИЛЬНАЯ ОТПРАВКА ФОТО (один раз!)
    try:
        with open('250mm_soviet.jpg', 'rb') as photo:  # твое имя файла
            bot.send_photo(
                chat_id, 
                photo, 
                caption=text, 
                reply_markup=markup, 
                parse_mode='Markdown'
            )
    except FileNotFoundError:
        # Если фото не найдено - отправляем только текст
        bot.send_message(
            chat_id, 
            text, 
            reply_markup=markup, 
            parse_mode='Markdown'
        )
        print("Фото 250mm_soviet.jpg не найдено!")

def show_soviet_300(chat_id):
    """Показывает варианты советского 300мм"""
    product = catalog['300mm_soviet']
    
    text = f"*{product['name']}*\n\n{product['description']}\n\n📌 *Варианты состояния:*"
    
    markup = types.InlineKeyboardMarkup(row_width=1)
    for variant in product['variants']:
        btn = types.InlineKeyboardButton(
            f"{variant['condition']} - {variant['price']}", 
            callback_data=f"variant_300mm_{variant['condition']}"
        )
        markup.add(btn)
    
    btn_back = types.InlineKeyboardButton("🔙 Назад в каталог", callback_data="back_to_catalog")
    markup.add(btn_back)
    
    try:
        with open(product['image'], 'rb') as photo:
            bot.send_photo(chat_id, photo, caption=text, reply_markup=markup, parse_mode='Markdown')
    except:
        bot.send_message(chat_id, text, reply_markup=markup, parse_mode='Markdown')

def show_400_options(chat_id):
    """Показывает варианты 400мм"""
    markup = types.InlineKeyboardMarkup(row_width=1)
    
    btn_400_short = types.InlineKeyboardButton("📏 Обычный 400мм - 12000₽", callback_data="prod_400mm_short")
    btn_400_long = types.InlineKeyboardButton("📏 С длинными губками (200мм)", callback_data="prod_400mm_long")
    btn_back = types.InlineKeyboardButton("🔙 Назад в каталог", callback_data="back_to_catalog")
    
    markup.add(btn_400_short, btn_400_long, btn_back)
    
    bot.send_message(chat_id, "📏 *Штангенциркули 400мм*\nВыберите вариант:", 
                    reply_markup=markup, parse_mode='Markdown')

def show_product_detail(chat_id, product_id, variant=None):
    """Показывает детальную информацию о товаре"""
    product = catalog[product_id]
    
    if variant:
        text = (
            f"*{product['name']}*\n\n"
            f"{product['description']}\n\n"
            f"📌 *Состояние:* {variant['condition']}\n"
            f"💰 *Цена:* {variant['price']}\n\n"
            f"❗️ *Важно:* Напайки всегда только новые с хранения!"
        )
    else:
        text = (
            f"*{product['name']}*\n\n"
            f"{product['description']}\n\n"
            f"💰 *Цена:* {product['price']}\n\n"
            f"❗️ *Важно:* Напайки всегда только новые с хранения!"
        )
    
    markup = types.InlineKeyboardMarkup(row_width=2)
    btn_buy = types.InlineKeyboardButton("📞 Связаться с продавцом", callback_data="contact")
    btn_back = types.InlineKeyboardButton("🔙 В каталог", callback_data="back_to_catalog")
    markup.add(btn_buy, btn_back)
    
    try:
        with open(product['image'], 'rb') as photo:
            bot.send_photo(chat_id, photo, caption=text, reply_markup=markup, parse_mode='Markdown')
    except:
        bot.send_message(chat_id, text, reply_markup=markup, parse_mode='Markdown')

# ========== ОБРАБОТКА INLINE КНОПОК ==========
@bot.callback_query_handler(func=lambda call: True)
def callback_handler(call):
    chat_id = call.message.chat.id
    message_id = call.message.message_id
    
    print(f"Нажата кнопка: {call.data}")  # 👈 Для отладки
    
    # КНОПКА СВЯЗИ С ПРОДАВЦОМ
    if call.data == "contact":
        bot.send_message(
            chat_id,
            "📞 КОНТАКТЫ ПРОДАВЦА\n\n"
            "👤 Telegram: @tverdosplav_instrument\n"
            "📱 По номеру телефона: +7 (923) 216-50-86\n\n"
            "✍️ Напишите, какой инструмент вас интересует!"
        )
        bot.answer_callback_query(call.id, "Контакты отправлены!")
        return
    
    # ВАРИАНТЫ СОВЕТСКИХ 250ММ
    if call.data.startswith("variant_250mm_"):
        condition = call.data.replace("variant_250mm_", "")
        
        prices = {
            "excellent": "8000₽",
            "good": "7500₽",
            "fair": "7000₽",
            "poor": "6500₽"
        }
        
        conditions = {
            "excellent": "Отличное состояние",
            "good": "Есть потертости",
            "fair": "Больше потертостей и царапин",
            "poor": "Царапины и пятна ржавчины"
        }
        
        text = (
            f"*Советский штангенциркуль 250мм*\n\n"
            f"📌 *Состояние:* {conditions.get(condition, 'Б/У')}\n"
            f"💰 *Цена:* {prices.get(condition, 'уточняйте')}\n\n"
            f"🔧 Твердосплавные пластины ВК6/ВК8\n"
            f"❗️ Напайки всегда только новые с хранения!"
        )
        
        markup = types.InlineKeyboardMarkup(row_width=2)
        btn_contact = types.InlineKeyboardButton("📞 Связаться с продавцом", callback_data="contact")
        btn_back = types.InlineKeyboardButton("🔙 Назад к выбору", callback_data="cat_soviet_250")
        markup.add(btn_contact, btn_back)
        
        bot.delete_message(chat_id, message_id)
        
        try:
            with open(f'soviet_250_{condition}.jpg', 'rb') as photo:
                bot.send_photo(chat_id, photo, caption=text, reply_markup=markup, parse_mode='Markdown')
        except:
            bot.send_message(chat_id, text, reply_markup=markup, parse_mode='Markdown')
        
        bot.answer_callback_query(call.id, f"Выбрано: {conditions.get(condition)}")
        return
    
    # ВАРИАНТЫ СОВЕТСКИХ 300ММ
    if call.data.startswith("variant_300mm_"):
        condition = call.data.replace("variant_300mm_", "")
        
        prices = {
            "excellent": "9000₽",
            "good": "8000₽",
            "fair": "7000₽"
        }
        
        conditions = {
            "excellent": "Отличное состояние",
            "good": "Хорошее состояние",
            "fair": "Следам эксплуатации"
        }
        
        text = (
            f"*Советский штангенциркуль 300мм*\n\n"
            f"📌 *Состояние:* {conditions.get(condition, 'Б/У')}\n"
            f"💰 *Цена:* {prices.get(condition, 'уточняйте')}\n\n"
            f"🔧 Твердосплавные пластины ВК6/ВК8\n"
            f"❗️ Напайки всегда только новые с хранения!"
        )
        
        markup = types.InlineKeyboardMarkup(row_width=2)
        btn_contact = types.InlineKeyboardButton("📞 Связаться с продавцом", callback_data="contact")
        btn_back = types.InlineKeyboardButton("🔙 Назад к выбору", callback_data="cat_soviet_300")
        markup.add(btn_contact, btn_back)
        
        bot.delete_message(chat_id, message_id)
        
        try:
            with open(f'soviet_300_{condition}.jpg', 'rb') as photo:
                bot.send_photo(chat_id, photo, caption=text, reply_markup=markup, parse_mode='Markdown')
        except:
            bot.send_message(chat_id, text, reply_markup=markup, parse_mode='Markdown')
        
        bot.answer_callback_query(call.id, f"Выбрано: {conditions.get(condition)}")
        return
    
    # ВОЗВРАТ В МЕНЮ
    if call.data == "back_to_menu":
        bot.delete_message(chat_id, message_id)
        start(call.message)
        return
    
    # НАЗАД В КАТАЛОГ
    if call.data == "back_to_catalog":
        bot.delete_message(chat_id, message_id)
        show_catalog(chat_id)
        return
    
    # ВЫБОР ТОВАРА
    if call.data.startswith("prod_"):
        product_id = call.data.replace("prod_", "")
        if product_id in catalog:
            bot.delete_message(chat_id, message_id)
            show_product_detail(chat_id, product_id)
        return
    
    # СОВЕТСКИЕ 250ММ (показать варианты)
    if call.data == "cat_soviet_250":
        bot.delete_message(chat_id, message_id)
        show_soviet_250(chat_id)
        return
    
    # СОВЕТСКИЕ 300ММ (показать варианты)
    if call.data == "cat_soviet_300":
        bot.delete_message(chat_id, message_id)
        show_soviet_300(chat_id)
        return
    
    # 400ММ ВАРИАНТЫ
    if call.data == "cat_400":
        bot.delete_message(chat_id, message_id)
        show_400_options(chat_id)
        return
    # ========== ЗАПУСК БОТА ==========
if __name__ == '__main__':
    print("🤖 Бот для продажи штангенциркулей запущен!")
    print("Нажми Ctrl+C для остановки")
    
    while True:
        try:
            bot.infinity_polling(timeout=60, long_polling_timeout=60)
        except Exception as e:
            logger.error(f"Ошибка: {e}")
            time.sleep(5)
            print("🔄 Перезапускаю бота...")