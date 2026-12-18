from django import forms
from Event.models import Event, Ticket
from django.forms import inlineformset_factory

class EventForm(forms.ModelForm):

    class Meta:
        model = Event
        fields = ['title', 'capacity', 'date', 'is_online', 'link']
        labels = {
            'title': 'Título',
            'capacity': 'Capacidade',
            'date': 'Data',
            'is_online': 'Online',
            'link': 'Link',
        }
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}), 
            'capacity': forms.NumberInput(attrs={'class': 'form-control'}),
            'date': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
            'is_online': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'link': forms.URLInput(attrs={'class': 'form-control'}),
        }

    def clean(self):
        cleaned_data = super().clean()
        is_online = cleaned_data.get('is_online')
        link = cleaned_data.get('link')

        if is_online and not link:
            self.add_error('link', 'O link do evento é obrigatório para eventos online.')
        return cleaned_data

    def clean_title(self):
        title = self.cleaned_data.get('title')
        title = title.strip()
        return title

TicketFormSet = inlineformset_factory(
    Event, 
    Ticket,
    fields=('name', 'price'), 
    extra=1, 
    can_delete=True,
    min_num=1,
    validate_min=True,
)