from Event.models import Event
from Event.forms import EventForm
from django.contrib import admin

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('title', 'capacity', 'date', 'is_online', 'link')
    list_filter = ('is_online',)
    search_fields = ('title', 'location')
    form = EventForm
