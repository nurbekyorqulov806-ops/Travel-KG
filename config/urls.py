from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from main import views
urlpatterns = [
    path("admin/", admin.site.urls),
    path("i18n/", include("django.conf.urls.i18n")),
    path("obyekt/<str:kind>/<int:pk>/", views.detail, name="detail"),
    path("marshrutlar/", views.routes, name="routes"),
    path("statistika/", views.stats, name="stats"),
    path("xarita/", views.map_page, name="map"),
    path("madaniyat/", views.culture, name="culture"),
    path("brendlar/", views.brands, name="brands"),
    path("bandlik/", views.occupancy, name="occupancy"),
    path("tasnif/", views.classification, name="classification"),
    path("haqida/", views.about, name="about"),
    path("transport/", views.transport, name="transport"),
    path("", views.home, name="home"),
    path("joylar/", views.places, name="places"),
    path("mehmonxonalar/", views.hotels, name="hotels"),
    path("mehmonxonalar.csv", views.hotels_csv, name="csv"),
    path("aloqa/", views.contact, name="contact"),
]
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
