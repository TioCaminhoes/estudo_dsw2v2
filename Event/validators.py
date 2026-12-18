from django.utils import timezone
from django.core.exceptions import ValidationError

def data_validator_date(value):
    if value < timezone.now():
        raise ValidationError("A data do evento não pode ser no passado.")