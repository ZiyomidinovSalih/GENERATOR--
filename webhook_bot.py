#!/usr/bin/env python3
"""
Telegram Bot - Webhook versiya (Vercel uchun)
Long polling o'rniga webhook rejimi
"""

import os
import json
import telebot
from flask import Flask, request, jsonify
import sqlite3
from datetime import datetime
import sys

# Config ma'lumotlarini import qilish
sys.path.append('.')
from config import *
from database import *
from utils import *

# Bot yaratish
bot = telebot.TeleBot(BOT_TOKEN, threaded=False)
app = Flask(__name__)

# Global o'zgaruvchilar
admin_data = {}

def get_employee_name(chat_id):
    """Chat ID bo'yicha xodim ismini topish"""
    for name, employee_id in EMPLOYEES.items():
        if employee_id == chat_id:
            return name
    return None

def show_admin_panel(message):
    """Admin paneliga yo'naltirish"""
    markup = telebot.types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add("📝 Vazifa yaratish", "📊 Hisobotlar")
    markup.add("👥 Xodimlar", "💰 Qarzdorlik")
    markup.add("👥 Mijozlar so'rovlari", "📂 Ma'lumotlar boshqaruvi")
    markup.add("🏠 Bosh sahifa")
    
    bot.send_message(
        message.chat.id,
        "🏛 **ADMIN PANELI**\n\n"
        "Quyidagi amallardan birini tanlang:",
        reply_markup=markup,
        parse_mode='Markdown'
    )

def show_employee_panel(message, employee_name):
    """Xodim paneliga yo'naltirish"""
    markup = telebot.types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add("📋 Mening vazifalarim", "📍 Joylashuv ulashish")
    markup.add("💰 Qarzdorlik", "🏠 Bosh sahifa")
    
    bot.send_message(
        message.chat.id,
        f"👤 **{employee_name.upper()} PANELI**\n\n"
        f"Salom {employee_name}! Quyidagi amallardan birini tanlang:",
        reply_markup=markup,
        parse_mode='Markdown'
    )

# Bot message handlers
@bot.message_handler(commands=['start'])
def start_message(message):
    """Botni boshlash"""
    clear_user_state(message.chat.id)
    
    markup = telebot.types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add("🔐 Admin", "👤 Xodim")
    markup.add("👥 Mijoz")
    
    bot.send_message(
        message.chat.id,
        "🤖 Vazifa boshqaruv botiga xush kelibsiz!\n\n"
        "Iltimos, rolingizni tanlang:",
        reply_markup=markup
    )

@bot.message_handler(func=lambda message: message.text == "🔐 Admin")
def admin_login(message):
    """Admin login"""
    set_user_state(message.chat.id, "admin_login")
    
    markup = telebot.types.ReplyKeyboardRemove()
    bot.send_message(
        message.chat.id,
        "🔑 Admin kodini kiriting:",
        reply_markup=markup
    )

@bot.message_handler(func=lambda message: get_user_state(message.chat.id)[0] == "admin_login")
def verify_admin_code(message):
    """Admin kod tekshirish"""
    if message.text == ADMIN_CODE:
        clear_user_state(message.chat.id)
        bot.send_message(message.chat.id, "✅ Muvaffaqiyatli kirildi!")
        show_admin_panel(message)
    else:
        bot.send_message(message.chat.id, "❌ Noto'g'ri kod! Qaytadan urinib ko'ring.")

@bot.message_handler(func=lambda message: message.text == "👤 Xodim")
def employee_login(message):
    """Xodim login"""
    employee_name = get_employee_name(message.chat.id)
    
    if employee_name:
        clear_user_state(message.chat.id)
        bot.send_message(
            message.chat.id,
            f"✅ Xush kelibsiz, {employee_name}!"
        )
        show_employee_panel(message, employee_name)
    else:
        markup = telebot.types.ReplyKeyboardMarkup(resize_keyboard=True)
        markup.add("🏠 Bosh sahifa")
        
        bot.send_message(
            message.chat.id,
            "❌ Siz ro'yxatda yo'qsiz!\n\n"
            "Admin bilan bog'laning.",
            reply_markup=markup
        )

@bot.message_handler(func=lambda message: message.text == "👥 Mijoz")
def customer_menu(message):
    """Mijoz menyusi"""
    markup = telebot.types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add("📞 Bog'lanish", "🏠 Bosh sahifa")
    
    bot.send_message(
        message.chat.id,
        "👥 MIJOZ PANELI\n\n"
        "Biz bilan bog'lanish uchun tugmani bosing:",
        reply_markup=markup
    )

# Standart text handler
@bot.message_handler(content_types=['text'])
def handle_text(message):
    """Barcha text messagelarni handle qilish"""
    state, data = get_user_state(message.chat.id)
    
    # Agar ma'lum bir state bo'lmasa, start message ko'rsatish
    if not state or state == "none":
        # Admin yoki xodim bo'lsa panel ko'rsatish
        if message.chat.id == ADMIN_CHAT_ID:
            show_admin_panel(message)
        else:
            employee_name = get_employee_name(message.chat.id)
            if employee_name:
                show_employee_panel(message, employee_name)
            else:
                start_message(message)
    
    # Bosh sahifa bosilganda
    if message.text == "🏠 Bosh sahifa":
        start_message(message)

# Webhook endpoints
@app.route('/', methods=['GET'])
def index():
    return jsonify({'status': 'Telegram Bot Webhook Active', 'mode': 'webhook'})

@app.route('/webhook', methods=['POST'])
def webhook():
    """Telegram webhook endpoint"""
    try:
        json_str = request.get_data(as_text=True)
        if not json_str:
            return jsonify({'error': 'No data received'}), 400
            
        # Telegram update ni parse qilish
        update = telebot.types.Update.de_json(json.loads(json_str))
        
        # Update ni bot process qilsin
        bot.process_new_updates([update])
        
        return jsonify({'status': 'ok'})
        
    except Exception as e:
        print(f"Webhook error: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/set-webhook', methods=['GET', 'POST'])
def set_webhook():
    """Webhook o'rnatish"""
    try:
        if request.method == 'GET':
            url = request.args.get('url')
        else:
            data = request.get_json()
            url = data.get('url') if data else None
            
        if not url:
            return jsonify({'error': 'URL parameter required'}), 400
            
        # Webhook o'rnatish
        webhook_url = f"{url}/webhook"
        result = bot.set_webhook(url=webhook_url)
        
        return jsonify({
            'status': 'success',
            'webhook_set': True,
            'url': webhook_url,
            'result': result
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/webhook-info', methods=['GET'])
def webhook_info():
    """Webhook holati"""
    try:
        info = bot.get_webhook_info()
        return jsonify({
            'url': info.url,
            'has_custom_certificate': info.has_custom_certificate,
            'pending_update_count': info.pending_update_count,
            'last_error_date': info.last_error_date,
            'last_error_message': info.last_error_message
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/remove-webhook', methods=['POST'])
def remove_webhook():
    """Webhook o'chirish"""
    try:
        result = bot.remove_webhook()
        return jsonify({'status': 'success', 'webhook_removed': True, 'result': result})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/health', methods=['GET'])
def health():
    """Server sog'ligi"""
    return jsonify({
        'status': 'ok',
        'mode': 'webhook',
        'bot_token': 'configured' if BOT_TOKEN else 'missing',
        'admin_id': ADMIN_CHAT_ID,
        'employees_count': len(EMPLOYEES)
    })

if __name__ == '__main__':
    # Ma'lumotlar bazasini tayyorlash
    init_database()
    
    print("🔗 Webhook Bot tayyor!")
    print(f"🔑 Bot Token: {'✅ Configured' if BOT_TOKEN else '❌ Missing'}")
    print(f"👑 Admin ID: {ADMIN_CHAT_ID}")
    print(f"👥 Xodimlar: {len(EMPLOYEES)} ta")
    
    # Development server
    app.run(host='0.0.0.0', port=8000, debug=True)