from django.utils.translation import get_language
KEYS = "places hotels routes stats transport contact cabinet login logout search".split()
T = {
 "uz": "Joylar|Mehmonxonalar|Marshrutlar|Statistika|Transport|Aloqa|Kabinet|Kirish|Chiqish|Qidirish",
 "ky": "Жайлар|Мейманканалар|Маршруттар|Статистика|Транспорт|Байланыш|Кабинет|Кирүү|Чыгуу|Издөө",
 "ru": "Места|Отели|Маршруты|Статистика|Транспорт|Контакты|Кабинет|Войти|Выйти|Поиск",
}
def tr(request):
    lang = (get_language() or "uz")[:2]
    return {"L": dict(zip(KEYS, T.get(lang, T["uz"]).split("|"))), "lang": lang}
