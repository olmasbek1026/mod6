from django.contrib.auth.models import User
from django.db import models
from django.db.models import Model
from django.db.models.fields import CharField


class Contact(Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    full_name = CharField(max_length=255)
    phone = CharField(max_length=255)
    email = models.EmailField(blank=True)
    address = CharField(max_length=255, blank=True)

