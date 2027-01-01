
from django.conf import settings
from django.db import models

class Event(models.Model):
    """Моделб для афиши предстоящих мероприятий без регистрации, просто для информации"""
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    event_date = models.DateTimeField()
    location = models.CharField(max_length=255)
    image = models.ImageField(upload_to='events/', blank=True, null=True)

