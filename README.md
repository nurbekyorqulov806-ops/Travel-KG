# Qirg‘iziston sayohat atlasi

Qirg‘izistonning hududlari, diqqatga sazovor joylari va mehmonxonalari haqida ma’lumotnoma sayt.
Bron va to‘lov yo‘q: mehmonxonaning rasmiy sayti kiritilgan bo‘lsa, foydalanuvchi o‘sha yerga yo‘naltiriladi.

## Sahifalar
| Manzil | Nima bor |
|---|---|
| `/` | statistika, hududlar, xarita, safar byudjeti kalkulyatori |
| `/joylar/` | joylar: qidiruv va hudud bo‘yicha filtr |
| `/mehmonxonalar/` | mehmonxonalar, rasmiy sayt tugmasi, CSV yuklab olish |
| `/obyekt/<tur>/<id>/` | batafsil sahifa: rasmlar, ob-havo, sharhlar, sevimlilar |
| `/xarita/` | qatlamlar, hudud filtri, yorug‘/qorong‘i ko‘rinish |
| `/marshrutlar/` | 3, 5 va 7 kunlik yo‘nalishlar |
| `/statistika/` | 2020, 2024, 2025 grafigi va dollar kursi |
| `/madaniyat/`, `/transport/`, `/aloqa/` | qo‘shimcha ma’lumot va xabar yuborish |
| `/royxat/`, `/hisob/login/`, `/kabinet/` | hisob va sevimlilar |
| `/admin/` | boshqaruv paneli |

## Ishga tushirish (Python 3.10+, internet kerak)
    python -m venv venv
    venv\Scripts\activate        # Linux/Mac: source venv/bin/activate
    pip install -r requirements.txt
    python manage.py makemigrations main
    python manage.py migrate
    python manage.py seed
    python manage.py createsuperuser
    python manage.py runserver
Sayt: http://127.0.0.1:8000

## Tuzilishi
- `config/`: sozlamalar va manzillar
- `main/models.py`: Region, Place, Hotel, Photo, Review, Favorite, Message
- `main/views.py`: sahifalar mantig‘i, marshrutlar va statistika
- `main/i18n.py`: menyu tarjimalari (UZ, KG, RU)
- `main/templates/`: HTML sahifalar
- `main/management/commands/seed.py`: boshlang‘ich ma’lumotlar

## Ma’lumot qo‘shish (admin panel)
- **Mehmonxona:** hudud, nom, manzil, rasmiy sayt. Kenglik va uzunlik kiritilsa, xaritada chiqadi.
- **Joy:** hudud, nom, turi, tavsif, koordinata.
- **Rasm (Photo):** joy yoki mehmonxonani tanlab yuklang. Faqat foydalanishga ruxsat berilgan rasmlar.

`seed` qayta ishga tushirilsa, ro‘yxatdagi mehmonxonalarning manzili va sayti boshlang‘ich qiymatga qaytadi.

## Tashqi xizmatlar
OpenStreetMap (xarita), Leaflet (unpkg), Open-Meteo (ob-havo), nbkr.kg (kurs), Google Fonts.

## Ma’lumot manbalari
Statistika (2025; grafikda 2020, 2024 ham): KR Milliy statistika qo‘mitasi raqamlari, OAV va ma’lumot saytlari orqali
(24.kg, The Asia Today, Wikipedia, kyrgyzstanplanner.com). Rasmiy ishlatishdan oldin stat.gov.kg’dan tekshiring.
Koordinatalar taxminiy. Mehmonxonalar ro‘yxati to‘liq emas va tekshirilishi kerak.

## Cheklovlar
- Sahifa matnlari asosan o‘zbekcha, KG va RU faqat menyu va ayrim tugmalarda.
- Hudud chegaralari chizilmagan.
- Serverga joylashdan oldin `SECRET_KEY`, `DEBUG=0`, `ALLOWED_HOSTS`, static va media fayllarini sozlang.

## v5 yangiliklari
Chap menyu, qorong‘i rejim, `/statistika/` grafiklari va jadvali (saralash, qidiruv, CSV/XLSX), yulduz va xizmat filtri,
`/taqqoslash/`, `/brendlar/`, `/haqida/`. Yulduz va xizmatlar admin panelda kiritilmaguncha bo‘sh turadi.
Qo‘shimcha CDN: Chart.js, SheetJS. Chegara kelishlari va geografiya manbasi: Trend.az (chegara xizmati ma’lumoti).

## v8
`/bandlik/` (mehmonlar oqimi, 2024 va 2025) va `/tasnif/` (obyektlar tarkibi, UNESCO, yulduzlar) qo‘shildi.
Yulduz va xizmatlar bron saytlaridan olingan (travelmyth.co.uk, tropki.com), rasmiy tasdiq emas.
