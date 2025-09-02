# 🚀 Vercel ga Deploy Qilish Yo'riqnomasi

## ✅ Tayyorlangan Fayllar:

### 1. **webhook_bot.py** - Webhook rejimi
- ✅ Long polling o'rniga webhook ishlatadi
- ✅ Vercel serverless uchun optimallashtirilgan
- ✅ Flask-based endpoint struktura

### 2. **vercel.json** - Vercel konfiguratsiya
- ✅ Python runtime sozladi
- ✅ Route mapping (webhook, health, set-webhook)
- ✅ Environment variables

### 3. **config.py** - Bot token saqlangan
- ✅ BOT_TOKEN to'g'ridan-to'g'ri config faylda

---

## 🔧 Deploy Jarayyoni:

### **1-QADAM: Vercel ga Upload**
```bash
# Git repository yaratish yoki mavjudini ishlatish
git add .
git commit -m "Webhook bot ready for Vercel"
git push

# Vercel CLI (ixtiyoriy)
npx vercel --prod
```

### **2-QADAM: Environment Variables**
Vercel dashboard da quyidagilarni o'rnating:
- `BOT_TOKEN` = sizning bot tokeningiz
- `ADMIN_CODE` = admin kod (1234)
- `ADMIN_CHAT_ID` = 7792775986

### **3-QADAM: Webhook O'rnatish**
Deploy bo'lgach, webhook URL ni o'rnating:

```bash
# Sizning vercel URL manzil
curl "https://your-bot-name.vercel.app/set-webhook?url=https://your-bot-name.vercel.app"
```

### **4-QADAM: Test Qilish**
- Bot Telegram da ishlay boshlaydi
- `/start` komandasini sinab ko'ring
- Health check: `https://your-bot-name.vercel.app/health`

---

## 🔍 Debugga:

### Webhook holati:
```bash
curl https://your-bot-name.vercel.app/webhook-info
```

### Webhook o'chirish:
```bash
curl -X POST https://your-bot-name.vercel.app/remove-webhook
```

---

## 📊 Tizim:

**✅ Long Polling → Webhook konvertatsiya yakunlandi**
- Vercel serverless uchun moslashtirildi
- Request-response modeli
- 30 soniya timeout
- Telegram webhook integration

Bot endi Vercel da ishlashga tayyor! 🎉