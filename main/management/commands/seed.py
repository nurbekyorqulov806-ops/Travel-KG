from django.core.management.base import BaseCommand
from main.models import Region, Place, Hotel

REGIONS = [
 ("Bishkek", "Bishkek", "Poytaxt: xiyobonlar, muzeylar va tog‘larga yaqinlik.", 42.875, 74.603),
 ("Chuy", "Tokmok", "Ala-Archa darasi va Burana minorasi shu viloyatda.", 42.84, 75.29),
 ("Issiqko‘l", "Qorako‘l", "Muzlamaydigan baland tog‘ ko‘li va kurortlar.", 42.49, 78.39),
 ("Norin", "Norin", "Yaylovlar, o‘tovlar va So‘ng-Ko‘l.", 41.43, 75.99),
 ("Talas", "Talas", "Manas dostoni bilan bog‘liq vodiy.", 42.52, 72.24),
 ("Jalolobod", "Jalolobod", "Yong‘oq o‘rmonlari va Sari-Chelak.", 40.93, 73.00),
 ("O‘sh viloyati", "O‘sh", "Oloy tog‘lari va janubiy yo‘nalishlar.", 40.20, 73.40),
 ("O‘sh shahri", "O‘sh", "Qadimiy shahar, Sulaymon tog‘i va bozor.", 40.53, 72.80),
 ("Botken", "Botken", "O‘rikzorlar va Turkiston tizmasi.", 40.06, 70.82),
]
PLACES = [
 ("Issiqko‘l", "Issiqko‘l", "Ko‘l", "Yozgi dam olishning asosiy manzili."),
 ("Norin", "So‘ng-Ko‘l", "Ko‘l", "Yozda o‘tovda tunash mumkin."),
 ("Norin", "Tosh-Rabot", "Tarix", "Ipak yo‘lidagi tosh karvonsaroy."),
 ("Chuy", "Ala-Archa", "Tabiat", "Bishkek yaqinidagi milliy bog‘."),
 ("Chuy", "Burana minorasi", "Tarix", "Qadimgi Bolasog‘un yodgorligi."),
 ("Jalolobod", "Arslonbob", "Tabiat", "Yong‘oq o‘rmoni va sharsharalar."),
 ("Jalolobod", "Sari-Chelak", "Ko‘l", "Qo‘riqxona ichidagi tog‘ ko‘li."),
 ("O‘sh shahri", "Sulaymon tog‘i", "Tarix", "UNESCO ro‘yxatidagi muqaddas tog‘."),
]
HOTELS = [("Bishkek", "Hyatt Regency Bishkek"), ("Bishkek", "Sheraton Bishkek"), ("Bishkek", "Novotel Bishkek City Center"),
          ("Bishkek", "Orion Hotel Bishkek"), ("Issiqko‘l", "Karven Four Seasons")]

MORE_PLACES = """Bishkek|Ala-Too maydoni|Shahar|Poytaxtning markaziy maydoni.
Bishkek|O‘sh bozori|Bozor|Mahalliy mahsulotlar va milliy taomlar.
Issiqko‘l|Jeti-O‘g‘uz|Tabiat|Qizil qoyalari bilan mashhur dara.
Issiqko‘l|Skazka darasi|Tabiat|Rang-barang yemirilgan qoyalar.
Issiqko‘l|Cho‘lponota petrogliflari|Tarix|Ochiq osmon ostidagi qoyatosh rasmlar.
Issiqko‘l|Oltin Arashan|Tabiat|Issiq buloqlar va tog‘ yo‘llari.
Norin|Ko‘l-Suu|Ko‘l|Qoyalar orasidagi ko‘l; chegara ruxsatnomasi kerak.
Talas|Manas Ordo|Tarix|Manasga bag‘ishlangan yodgorlik majmuasi.
O‘sh viloyati|Lenin cho‘qqisi|Tog‘|7134 metrli cho‘qqi, alpinistlar manzili.
Botken|Oygul-Tosh|Tabiat|Noyob oygul o‘sadigan tog‘."""
MORE_HOTELS = """Bishkek|Jannat Regency|Aaly Tokombaev ko‘chasi, 21/2|
Bishkek|Ambassador Hotel||
Bishkek|Plaza Hotel||
Bishkek|Park Hotel||
Bishkek|Golden Dragon Hotel||
Bishkek|Solutel Hotel||
Bishkek|Garden Hotel||
Bishkek|My Hotel||
Bishkek|Futuro||
Bishkek|Madison Ave||
Bishkek|Bishkek Centrum Hotel||
Bishkek|Interhouse (xostel)||
Chuy|Jannat Resort||
Chuy|Maryotel||
Bishkek|Hyatt Regency Bishkek|Abdrahmanov ko‘chasi, 191|https://www.hyatt.com/hyatt-regency/en-US/bishk-hyatt-regency-bishkek
Bishkek|Sheraton Bishkek|Kiyev ko‘chasi, 148B|https://www.marriott.com/en-us/hotels/frusi-sheraton-bishkek/overview/
Bishkek|Novotel Bishkek City Center|Chingiz Aytmatov shoh ko‘chasi, 397|https://all.accor.com/hotel/A145/index.en.shtml
Bishkek|Orion Hotel Bishkek|Erkindik xiyoboni, 21|"""

COORDS = """Ala-Too maydoni|42.876|74.604
O‘sh bozori|42.874|74.570
Issiqko‘l|42.45|77.25
So‘ng-Ko‘l|41.83|75.13
Tosh-Rabot|40.82|75.29
Ala-Archa|42.56|74.48
Burana minorasi|42.75|75.25
Arslonbob|41.34|72.93
Sari-Chelak|41.86|71.95
Sulaymon tog‘i|40.53|72.78
Jeti-O‘g‘uz|42.34|78.23
Skazka darasi|42.15|77.35
Cho‘lponota petrogliflari|42.66|77.06
Oltin Arashan|42.37|78.61
Ko‘l-Suu|40.70|76.40
Manas Ordo|42.52|72.37
Lenin cho‘qqisi|39.34|72.87"""

class Command(BaseCommand):
    def handle(self, *args, **kwargs):
        for name, center, about, lat, lng in REGIONS:
            Region.objects.get_or_create(name=name, defaults=dict(center=center, about=about, lat=lat, lng=lng))
        r = {x.name: x for x in Region.objects.all()}
        for reg, name, kind, about in PLACES:
            Place.objects.get_or_create(region=r[reg], name=name, defaults=dict(kind=kind, about=about))
        for reg, name in HOTELS:
            Hotel.objects.get_or_create(region=r[reg], name=name)
        self.stdout.write("Ma'lumotlar yuklandi.")
        for line in MORE_PLACES.splitlines():
            reg, name, kind, about = line.split("|")
            Place.objects.get_or_create(region=r[reg], name=name, defaults=dict(kind=kind, about=about))
        for line in MORE_HOTELS.splitlines():
            reg, name, address, site = line.split("|")
            Hotel.objects.update_or_create(region=r[reg], name=name, defaults=dict(address=address, website=site))
        self.stdout.write(f"Joylar: {Place.objects.count()}, mehmonxonalar: {Hotel.objects.count()}")
        for line in COORDS.splitlines():
            name, lat, lng = line.split("|")
            Place.objects.filter(name=name).update(lat=float(lat), lng=float(lng))
        for word, brand in (("Hyatt", "Hyatt"), ("Sheraton", "Marriott (Sheraton)"), ("Novotel", "Accor (Novotel)")):
            Hotel.objects.filter(name__startswith=word).update(brand=brand)
        for name, stars in (("Hyatt Regency Bishkek", 5), ("Sheraton Bishkek", 5), ("Novotel Bishkek City Center", 5), ("Plaza Hotel", 4), ("Bishkek Centrum Hotel", 3)):
            Hotel.objects.filter(name=name).update(stars=stars)
        Hotel.objects.filter(name="Sheraton Bishkek").update(services="Basseyn, SPA, Sauna, Restoran, Wi-Fi, Nonushta, Fitnes, Avtoturargoh")
        Hotel.objects.filter(name="Novotel Bishkek City Center").update(services="Basseyn, Restoran, Wi-Fi, Fitnes, Avtoturargoh")
        Hotel.objects.get_or_create(region=r["Bishkek"], name="Ramada by Wyndham Bishkek Centre", defaults={"stars": 4})
