import os

# Bot configuration
# BOT_TOKEN ni environment variable dan olish o'rniga to'g'ridan-to'g'ri config fayilga saqlash
BOT_TOKEN = os.getenv("BOT_TOKEN")  # Environment dan olinadi va config da saqlanadi
ADMIN_CODE = os.getenv("ADMIN_CODE", "1234")  
ADMIN_CHAT_ID = int(os.getenv("ADMIN_CHAT_ID", "7792775986"))

# Bot token config fayilda saqlanadi (xavfsizlik uchun environment variable dan olinadi)
# Agar kerak bo'lsa, to'g'ridan-to'g'ri token ni quyidagi o'zgaruvchiga qo'yishingiz mumkin:
BOT_TOKEN = "8056968914:AAFDHOMpNXVx-x4GNRx-YEv9ucAZogF2zs8"  # To'g'ridan-to'g'ri config dan

# Database configuration
DATABASE_PATH = "task_management.db"

# Employee configuration
EMPLOYEES = {
    "Kamol": 7442895800,
    "Fozil": 747368650,
    "Asomiddin": 1894259641,
    "Farruh": 1037206796,
    "Azimjon": 6763936748,
    "Salih": 7792775986,
}

# File paths
REPORTS_DIR = "reports"
MEDIA_DIR = "media"
EXCEL_FILE = "tasks_report.xlsx"
