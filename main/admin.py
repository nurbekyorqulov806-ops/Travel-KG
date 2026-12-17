from django.contrib import admin
from .models import Region, Place, Hotel, Photo, Message
admin.site.register([Region, Place, Hotel, Photo, Message])
