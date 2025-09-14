from django.contrib import admin
from .models import to_do

# Register your models here.
class to_admin(admin.ModelAdmin):
    list_display = ["name", "time"]
    search_fields = ["name", "time", "location"]
admin.site.register(to_do, to_admin)