from django.http import Http404
from django.db.models import Count
import csv
from django import forms
from django.contrib import messages
from django.http import HttpResponse
from django.shortcuts import render, redirect
from .models import Region, Place, Hotel, Message

# Manba: KR Milliy statistika qo'mitasi ma'lumotlari (2025), OAV orqali
STATS = [("5,3 mln", "turizm xizmatidan foydalanganlar"), ("770 ming", "uyushgan sektordagi xorijliklar"),
         ("388", "mehmonxona va o‘xshash obyekt"), ("2 316", "mehmon uyi")]

def home(request):
    regions = Region.objects.all()
    points = [{"n": r.name, "c": r.center, "p": [r.lat, r.lng]} for r in regions]
    return render(request, "main/home.html", {"regions": regions, "points": points, "stats": STATS})

def filtered(request, qs):
    q, region = request.GET.get("q", "").strip(), request.GET.get("region", "")
    if q: qs = qs.filter(name__icontains=q)
    if region.isdigit(): qs = qs.filter(region_id=region)
    if qs.model is Hotel:
        stars, service = request.GET.get("stars", ""), request.GET.get("service", "")
        if stars.isdigit(): qs = qs.filter(stars=stars)
        if service: qs = qs.filter(services__icontains=service)
    return qs.select_related("region").order_by("name")

def listing(request, model, title):
    return render(request, "main/list.html", {"items": filtered(request, model.objects.all()), "title": title,
        "regions": Region.objects.all(), "is_hotel": model is Hotel, "services": ["Basseyn", "Restoran", "SPA", "Wi-Fi", "Avtoturargoh", "Nonushta", "Fitnes"]})

def places(request): return listing(request, Place, "Diqqatga sazovor joylar")
def hotels(request): return listing(request, Hotel, "Mehmonxonalar")

def hotels_csv(request):
    res = HttpResponse(content_type="text/csv; charset=utf-8")
    res["Content-Disposition"] = 'attachment; filename="mehmonxonalar.csv"'
    res.write("\ufeff")
    w = csv.writer(res)
    w.writerow(["Nomi", "Hudud"])
    w.writerows([h.name, h.region.name] for h in filtered(request, Hotel.objects.all()))
    return res

class ContactForm(forms.ModelForm):
    class Meta:
        model = Message
        fields = ["name", "email", "text"]

def contact(request):
    form = ContactForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, "Xabaringiz yuborildi.")
        return redirect("contact")
    return render(request, "main/contact.html", {"form": form})

from urllib.request import urlopen
from xml.etree import ElementTree
from django.core.cache import cache
from django.shortcuts import get_object_or_404
from django.utils import timezone






def rate():
    value = cache.get("usd")
    if value is None:
        try:
            with urlopen("https://www.nbkr.kg/XML/daily.xml", timeout=3) as r:
                root = ElementTree.fromstring(r.read())
            value = root.find("./Currency[@ISOCode='USD']/Value").text
        except Exception:
            value = ""
        cache.set("usd", value, 3600)
    return value

def stats(request):
    charts = [
        {"title": "Turizm statistikasidagi tashrif buyuruvchilar", "type": "line", "labels": [2020, 2024, 2025], "data": [463900, 3658500, 5310000]},
        {"title": "Chegara orqali kelishlar (chegara xizmati)", "type": "line", "labels": [2023, 2024], "data": [8544000, 8625000]},
        {"title": "Xorijliklar geografiyasi, 2024 (%)", "type": "bar", "labels": ["O‘zbekiston", "Qozog‘iston", "Rossiya", "Boshqalar"], "data": [61.7, 28.3, 5.6, 4.4]},
        {"title": "Obyekt turlari, 2025", "type": "doughnut", "labels": ["Mehmonxona va o‘xshash", "Mehmon uyi"], "data": [388, 2316]},
    ]
    starred = Hotel.objects.exclude(stars=None).values("stars").annotate(n=Count("id")).order_by("stars")
    if starred:
        charts.append({"title": "Katalogdagi yulduzlar", "type": "doughnut", "labels": [f"{x['stars']} yulduz" for x in starred], "data": [x["n"] for x in starred]})
    regions = Region.objects.annotate(p=Count("places", distinct=True), h=Count("hotels", distinct=True))
    return render(request, "main/stats.html", {"charts": charts, "regions": regions, "usd": rate()})



def about(request): return render(request, "main/about.html")



def map_page(request):
    points = [{"t": "region", "n": r.name, "p": [r.lat, r.lng], "r": r.pk,
               "i": f"Joylar: {r.places.count()}, mehmonxonalar: {r.hotels.count()}", "u": f"/joylar/?region={r.pk}"}
              for r in Region.objects.all()]
    for kind, model in (("place", Place), ("hotel", Hotel)):
        for o in model.objects.exclude(lat=None).exclude(lng=None).select_related("region"):
            points.append({"t": kind, "n": o.name, "p": [o.lat, o.lng], "r": o.region_id,
                           "i": o.region.name, "u": f"/obyekt/{kind}/{o.pk}/"})
    return render(request, "main/map.html", {"points": points, "regions": Region.objects.all()})

K = "https://en.kabar.kg/news/kyrgyzstans-tourist-flow-increases-by-45-in-2025/"
G = "https://24.kg/english/367618_Kyrgyzstans_tourism_sector_revenue_exceeds_1_billion_at_year-end_2025/"

def chart(title, kind, labels, sets):
    return {"title": title, "type": kind, "labels": labels, "sets": [{"label": a, "data": b} for a, b in sets]}

def occupancy(request):
    cards = [("5,31 mln", "jami dam oluvchi, +45,2%"), ("3,57 mln", "uyushgan sektor, +50,3%"),
             ("1,73 mln", "uyushmagan sektor, +36,2%"), ("2,63 mln", "Issiqko‘l viloyati, +32,1%")]
    rows = [("Jami dam oluvchilar, mln", 3.66, 5.31), ("Issiqko‘l viloyati, mln", 1.99, 2.63),
            ("Issiqko‘ldagi mehmon uylari", 2013, 2316), ("Mehmon qabul qiluvchi xonadonlar (Issiqko‘l)", 4866, 6330),
            ("Turizmning YaIMdagi ulushi, %", 3.6, 3.8)]
    charts = [chart("Sektorlar bo‘yicha, mln kishi", "bar", ["2024", "2025"], [("Uyushgan", [2.38, 3.57]), ("Uyushmagan", [1.27, 1.73])]),
              chart("Issiqko‘l va boshqa hududlar, 2025 (mln)", "doughnut", ["Issiqko‘l", "Boshqa"], [("mln", [2.63, 2.68])]),
              chart("Turizm sohasi daromadi, 2025 (mlrd som)", "bar", ["Restoranlar", "Transport", "Mehmonxonalar"], [("mlrd som", [26.1, 17.3, 11.1])])]
    return render(request, "main/occupancy.html", {"cards": cards, "rows": rows, "charts": charts, "src": [K, G]})

def classification(request):
    types = [("Mehmonxona va o‘xshash", 388), ("Ixtisoslashgan", 188), ("O‘tov lagerlari", 114),
             ("Turagentlik va byurolar", 102), ("Boshqa turistik obyektlar", 39), ("Tabiat bog‘lari va qo‘riqxonalar", 11)]
    unesco = [("Sulaymon-Too", 2009, "O‘shdagi muqaddas tog‘, mamlakatning birinchi Jahon merosi obyekti."),
              ("Ipak yo‘li: Chanan–Tyanshan yo‘lagi", 2014, "Chuy vodiysidagi qadimiy shahar xarobalari, jumladan Burana (Bolasog‘un). Qozog‘iston va Xitoy bilan qo‘shma obyekt."),
              ("G‘arbiy Tyanshan", 2016, "Sari-Chelak va Besh-Aral kabi qo‘riqlanadigan hududlar. Qozog‘iston va O‘zbekiston bilan qo‘shma obyekt.")]
    stars = Hotel.objects.exclude(stars=None).select_related("region").order_by("-stars", "name")
    charts = [chart("Obyektlar tarkibi, 2025", "doughnut", [a for a, b in types], [("soni", [b for a, b in types])])]
    return render(request, "main/classification.html", {"types": types, "unesco": unesco, "stars": stars, "charts": charts})


def detail(request, kind, pk):
    model = {"place": Place, "hotel": Hotel}.get(kind)
    if not model:
        raise Http404
    o = get_object_or_404(model, pk=pk)
    return render(request, "main/detail.html", {"o": o, "kind": kind, "photos": o.photo_set.all(), "geo": [o.region.lat, o.region.lng]})

def guide(title, lead, sections):
    def view(request):
        return render(request, "main/cards.html", {"title": title, "lead": lead,
            "sections": [(h, [c.split("|") for c in body.strip().split("\n")]) for h, body in sections]})
    return view

transport = guide("Transport", "Mamlakatga kelish va hududlar bo‘ylab harakatlanish yo‘llari. Jadval va narxlar o‘zgarib turadi, safardan oldin tekshiring.", [
("Aeroportlar", """Manas xalqaro aeroporti|Manas International Airport|Mamlakatning asosiy havo darvozasi, Bishkek shimolida joylashgan. Xalqaro reyslarning katta qismi shu yerga qo‘nadi. Shaharga taksi, avtobus yoki transfer bilan borish mumkin.
O‘sh aeroporti|Osh Airport|Janubiy hududlarning asosiy aeroporti. Bishkek bilan ichki reyslar tog‘li yo‘lda o‘tadigan uzoq vaqtni tejaydi.
Issiqko‘l aeroporti|Issyk-Kul International Airport|Tamchi qishlog‘i yonida joylashgan. Reyslar asosan yozgi mavsumga bog‘liq, shuning uchun jadvalni oldindan ko‘ring."""),
("Yerda harakatlanish", """Marshrutka|Marshrutka|Shaharlar va qishloqlar orasidagi eng keng tarqalgan transport. Avtovokzaldan joylar to‘lganda jo‘naydi. Naqd som olib yuring.
Taksi|Taxi|Shaharda mobil ilova orqali chaqirish qulay. Shaharlararo yo‘lda narxni jo‘nashdan oldin kelishib oling.
Temir yo‘l|Bishkek-2 railway station|Tarmoq qisqa. Yozda Bishkekdan Issiqko‘l bo‘yidagi Balikchiga poyezd qatnaydi.
Trolleybus va avtobus|Trolleybuses in Bishkek|Bishkekda shahar ichida arzon transport. Ertalab va kechki paytda gavjum bo‘ladi.""")])

culture = guide("Madaniyat va taomlar", "Ko‘chmanchi an’analar, hunarmandchilik va dasturxon.", [
("Milliy taomlar", """Beshbarmoq|Beshbarmak|Qaynatilgan go‘sht va yupqa xamirdan tayyorlanadigan bayramona taom. Mehmonga hurmat belgisi sifatida tortiladi.
Lag‘mon|Laghman (food)|Cho‘zma ugra, go‘sht va sabzavotli qayladan iborat. Sho‘rva yoki qovurma ko‘rinishida beriladi.
Manti|Manti (food)|Bug‘da pishirilgan go‘shtli xamir taomi. Ko‘pincha piyoz va qovoq qo‘shiladi.
O‘sh palovi|Pilaf|Janubda mashhur, o‘zgancha guruch bilan damlanadi. Katta qozonda tayyorlanadi.
Qimiz|Kumis|Biya sutidan achitib olinadigan ichimlik. Yozda yaylovlarda ko‘p uchraydi.
Bo‘g‘irsoq|Baursak|Yog‘da qovurilgan xamir bo‘laklari. Choy dasturxonining ajralmas qismi."""),
("An’analar va hunarmandchilik", """O‘tov (boz uy)|Yurt|Yog‘och sinch va kigizdan yig‘iladigan ko‘chma uy. Uning tepa halqasi tunduk davlat bayrog‘ida tasvirlangan.
Shirdak|Shyrdak|Rangli kigiz bo‘laklaridan tikiladigan gilam. Naqshlarida tabiat va ramzlar aks etadi.
Qo‘muz|Komuz|Uch torli milliy cholg‘u. Kuylar va oqinlar ijrosiga jo‘r bo‘ladi.
Manas dostoni|Epic of Manas|Xalq og‘zaki ijodining ulkan yodgorligi. Manaschilar uni yoddan ijro etadi.
Ko‘k-bo‘ri|Kokpar|Otliq jamoalar o‘rtasidagi an’anaviy o‘yin. Bayram va festivallarda o‘tkaziladi.
Burgut bilan ov|Hunting with eagles|Avloddan avlodga o‘tadigan san’at. Issiqko‘l janubida namoyishlar ko‘rish mumkin.""")])

routes = guide("Marshrutlar", "Tayyor yo‘nalishlar. Tog‘ yo‘llari ob-havoga bog‘liq, vaqt zaxirasi qoldiring.", [
("3, 5 va 7 kunlik safarlar", """3 kun: Bishkek va Chuy|Ala Archa National Park|1-kun: Bishkek maydonlari va O‘sh bozori. 2-kun: Ala-Archa darasida piyoda sayr. 3-kun: Burana minorasi.
5 kun: Issiqko‘l halqasi|Issyk-Kul|1-kun: Cho‘lponotaga yo‘l va petrogliflar. 2-kun: ko‘l bo‘yi. 3-kun: Qorako‘l. 4-kun: Jeti-O‘g‘uz. 5-kun: janubiy qirg‘oq orqali qaytish.
7 kun: Norin yaylovlari|Song-Kul|1–2-kun: Qo‘chqor va So‘ng-Ko‘lga chiqish. 3–4-kun: o‘tovda tunash. 5-kun: Norin. 6-kun: Tosh-Rabot. 7-kun: Bishkekka qaytish.
6 kun: Janub|Sulayman Mountain|1–2-kun: O‘sh va Sulaymon tog‘i. 3–4-kun: Arslonbob o‘rmoni. 5–6-kun: Sari-Chelak.""")])

brands = guide("Xalqaro brendlar", "Bishkekda faoliyat yuritayotgan xalqaro mehmonxona brendlari.", [
("Brendlar", """Hyatt Regency|Hyatt|AQShning Hyatt tarmog‘iga mansub. Bishkek markazida, Ala-Too maydoni yaqinida joylashgan, ishbilarmon va sayyohlarga mo‘ljallangan.
Sheraton (Marriott)|Sheraton Hotels and Resorts|Marriott International tarkibidagi brend. Sheraton Bishkek Kiyev ko‘chasida joylashgan, basseyn va SPA xizmatlari ko‘rsatilgan.
Novotel (Accor)|Novotel|Fransiyaning Accor guruhiga kiradi. Novotel Bishkek City Center oilaviy va xizmat safarlari uchun mo‘ljallangan.""")])
