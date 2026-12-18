from django.db import transaction
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView
from Event.models import Event
from Event.forms import EventForm, TicketFormSet
from django.utils import timezone
from django.contrib.auth.mixins import LoginRequiredMixin

class AuthorRequiredMixin:
    def dispatch(self, request, *args, **kwargs):
        obj = self.get_object()
        if obj.author != self.request.user:
            return self.handle_no_permission()
        return super().dispatch(request, *args, **kwargs)

class TicketFormSetMixin:
    def get_formset(self):
        if self.request.method == 'POST':
            return TicketFormSet(self.request.POST, instance=self.object)
        else:
            return TicketFormSet(instance=self.object)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['ticket_formset'] = self.get_formset()
        return context
    
    def form_valid(self, form):
        tickets_formset = self.get_formset()
        if not tickets_formset.is_valid():
            return self.form_invalid(form)

        with transaction.atomic():
            response = super().form_valid(form)
            tickets_formset.instance = self.object
            tickets_formset.save()
        return response

class EventListView(ListView):
    model = Event
    template_name = 'index.html'
    context_object_name = 'events'

    def get_queryset(self):
        return Event.objects.filter(date__gte=timezone.now()).order_by('date')

class EventDetailView(LoginRequiredMixin, TicketFormSetMixin, DetailView):
    model = Event
    template_name = 'event_detail.html'
    context_object_name = 'event'

    def get_queryset(self):
        return Event.objects.filter(pk=self.kwargs['pk'])

class EventCreateView(TicketFormSetMixin, LoginRequiredMixin, CreateView):
    model = Event
    template_name = 'event_form.html'
    context_object_name = 'event'
    success_url = reverse_lazy('event_list')
    form_class = EventForm

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)

class EventUpdateView(AuthorRequiredMixin, TicketFormSetMixin, LoginRequiredMixin, UpdateView):
    model = Event
    template_name = 'event_form.html'
    context_object_name = 'event'
    success_url = reverse_lazy('event_list')
    form_class = EventForm

    def form_valid(self, form):
        return super().form_valid(form)

    def handle_no_permission(self):
        return render(self.request, '403.html', status=403)

class EventDeleteView(LoginRequiredMixin, DeleteView):
    model = Event
    template_name = 'event_confirm_delete.html'
    context_object_name = 'event'
    success_url = reverse_lazy('event_list')

    def handle_no_permission(self):
        return render(self.request, '403.html', status=403)


