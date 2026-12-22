# TOPCHI bot

TOPCHI — o‘zbek tilidagi Telegram bot. Bot `aiogram 3` kutubxonasidan foydalanadi va foydalanuvchilarni SQLite bazasida saqlaydi.

## Imkoniyatlar

- `/start` — botni ishga tushirish va o‘zbekcha menyuni ko‘rsatish.
- `🌐 Tarjimon` — tarjimon bo‘limi.
- `🤖 AI yordamchi` — AI yordamchi bo‘limi.
- `🧠 Bilimdon` — bilim va viktorina bo‘limi.
- `🖼 Rasm o’qish` — rasm matnini o‘qish bo‘limi.
- `/stats` — faqat admin uchun foydalanuvchilar statistikasini ko‘rsatish.

Hozirgi versiyada xizmat tugmalari demo javoblarni qaytaradi; asosiy AI, tarjima, viktorina va OCR xizmatlarini keyingi bosqichda ulash mumkin.

## O‘rnatish

```bash
git clone https://github.com/asliddinsh08-debug/topchi-bot.git
cd topchi-bot
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Environment variable’lar

Bot tokeni kodga yozilmaydi. Ishga tushirishdan oldin quyidagilarni belgilang:

```bash
export BOT_TOKEN="Telegram bot tokeni"
export ADMIN_ID="Telegram numeric user ID"
```

`ADMIN_ID` o‘rnatilmasa, `/stats` buyrug‘i hech bir foydalanuvchiga ochilmaydi. SQLite fayli sukut bo‘yicha `topchi.db` nomi bilan yaratiladi. Zarur bo‘lsa, `DATABASE_PATH` orqali boshqa yo‘l berish mumkin.

## Ishga tushirish

```bash
python main.py
```

Bot polling rejimida ishlaydi. `topchi.db` fayli birinchi ishga tushirishda avtomatik yaratiladi.

## GitHub Actions orqali vaqtinchalik test

Repository sozlamalarida **Settings → Secrets and variables → Actions** bo‘limidan quyidagi repository secret’larni yarating:

```text
BOT_TOKEN = BotFather bergan token
ADMIN_ID = Telegram numeric user ID
```

Keyin GitHub’dagi **Actions → Run TOPCHI bot temporarily → Run workflow** orqali ishga tushiring. Workflow tokenni kodga yozmaydi va secret qiymatlarini logga chiqarmaydi.

Bu konfiguratsiya faqat vaqtinchalik test uchun. GitHub Actions job’i cheklangan vaqt ishlaydi; job tugaganda polling bot ham to‘xtaydi. 24/7 ishlash uchun doimiy hosting kerak bo‘ladi.

## Litsenziya

Ushbu loyiha TOPCHI botining boshlang‘ich versiyasi sifatida tayyorlangan.
