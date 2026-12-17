from django.db import models

class Region(models.Model):
    name = models.CharField("Nomi", max_length=60, unique=True)
    center = models.CharField("Markazi", max_length=60)
    about = models.TextField("Tavsif")
    lat = models.FloatField()
    lng = models.FloatField()
    def __str__(self): return self.name

class Place(models.Model):
    region = models.ForeignKey(Region, models.CASCADE, related_name="places")
    name = models.CharField("Nomi", max_length=100)
    kind = models.CharField("Turi", max_length=30)
    lat = models.FloatField("Kenglik", null=True, blank=True)
    lng = models.FloatField("Uzunlik", null=True, blank=True)
    about = models.TextField("Tavsif")
    def __str__(self): return self.name

class Hotel(models.Model):
    region = models.ForeignKey(Region, models.CASCADE, related_name="hotels")
    name = models.CharField("Nomi", max_length=100)
    stars = models.PositiveSmallIntegerField("Yulduz", null=True, blank=True)
    website = models.URLField("Sayt", max_length=300, blank=True)
    services = models.CharField("Xizmatlar (vergul bilan)", max_length=300, blank=True)
    brand = models.CharField("Brend", max_length=60, blank=True)
    address = models.CharField("Manzil", max_length=200, blank=True)
    lat = models.FloatField("Kenglik", null=True, blank=True)
    lng = models.FloatField("Uzunlik", null=True, blank=True)
    def __str__(self): return self.name

class Message(models.Model):
    name = models.CharField("Ismingiz", max_length=60)
    email = models.EmailField("Email")
    text = models.TextField("Xabar", max_length=1000)
    created = models.DateTimeField(auto_now_add=True)
    def __str__(self): return f"{self.name} ({self.email})"

from django.conf import settings

class Target(models.Model):
    """Joy yoki mehmonxonaga bog'lanadigan yozuvlar uchun asos."""
    place = models.ForeignKey(Place, models.CASCADE, null=True, blank=True)
    hotel = models.ForeignKey(Hotel, models.CASCADE, null=True, blank=True)
    class Meta: abstract = True

class Photo(Target):
    image = models.ImageField("Rasm", upload_to="photos/")



