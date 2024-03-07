from django.db import models, transaction
from django.db.models.fields.related import ForeignKey
from django.contrib.auth.models import AbstractUser
import requests
from django.utils.translation import gettext_lazy as _

# Create your models here.


class User(AbstractUser):
    class RoleChoices(models.TextChoices):
        CREATOR = "CR", _("Creator")
        SUBSCRIBER = "SB", _("Subscriber")
    profile_photo = models.ImageField()
    role = models.CharField(max_length=30, choices=RoleChoices.choices)


class Category(models.Model):
    name = models.CharField(max_length=50)
    date_added = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['date_added']

    def __str__(self):
        return self.name

    @transaction.atomic
    def disable(self):
        if self.active is False:
            return
        self.active = False
        self.save()

        # self.products.update(active=False)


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

    def call_external_api(self, method, url):
        return requests.request(method, url)

    @property
    def ecoscore(self):
        response = self.call_external_api('GET',
                                          'https://world.openfoodfacts.org/api/v0/product/3229820787015.json')
        if response.status_code == 200:
            return response.json()['product']['ecoscore_grade']
