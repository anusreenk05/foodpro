from django.contrib import admin

# Register your models here.
from . models import *

admin.site.register(user_register)
# admin.site.register(Menu_Details)
admin.site.register(Booking_tb)
