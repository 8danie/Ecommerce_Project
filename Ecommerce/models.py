from django.db import models
from django.db.models.fields.related import ForeignKey
from django.contrib.auth.models import AbstractUser

# Create your models here.


class User(AbstractUser):
    class RoleChoices(models.TextChoices):
        CREATOR = "CR", ("Creator")
        SUBSCRIBER = "SB", ("Subscriber")
    profile_photo = models.ImageField()
    role = models.CharField(max_length=30, choices=RoleChoices.choices)


class Category(models.Model):
    name = models.CharField(max_length=50)
    date_added = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['date_added']

    def __str__(self):
        return self.name


class Product(models.Model):
    title = models.CharField(max_length=50)
    price = models.IntegerField()
    description = models.TextField()
    category = ForeignKey(
            Category, related_name='categorie', on_delete=models.CASCADE)
    image = models.ImageField(upload_to="image")
    date_added = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)
    in_stock = models.BooleanField(default=True)

    class Meta:
        ordering = ['date_added']

    def __str__(self):
        return self.title
