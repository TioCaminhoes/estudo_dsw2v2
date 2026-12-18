from django.db import models
from django.core.validators import MinLengthValidator, MinValueValidator, MaxValueValidator
from Event.validators import data_validator_date

class Event(models.Model):
    title = models.CharField(max_length=100, validators=[MinLengthValidator(5)])
    capacity = models.PositiveIntegerField(validators=[MinValueValidator(1), MaxValueValidator(500)])
    date = models.DateTimeField(validators=[data_validator_date])
    is_online = models.BooleanField('online', default=False)
    link = models.URLField(blank=True, null=True)
    author = models.ForeignKey('users.CustomUser', on_delete=models.CASCADE, related_name='events')

    def __str__(self):
        return self.title

class Ticket(models.Model):
    event = models.ForeignKey(Event, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=8, decimal_places=2)

    def __str__(self):
        return f"{self.name} - {self.event.title}"
