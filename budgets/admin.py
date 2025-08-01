from django.contrib import admin

# Register your models here.
from .models import Brand, Campaign, Spend

admin.site.register(Brand)
admin.site.register(Campaign)
admin.site.register(Spend)
