from django.contrib import admin
from django.utils.html import format_html
from .models import Event

class EventAdmin(admin.ModelAdmin):
    list_display = ('title', 'event_date', 'location', 'image')


    