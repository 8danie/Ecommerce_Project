from django.db import models, transaction
from django.db.models.fields.related import ForeignKey
from django.contrib.auth.models import AbstractUser, Group
import requests
from django.utils.translation import gettext_lazy as _

# Create your models here.


class User(AbstractUser):
    class RoleChoices(models.TextChoices):
        SELLER = "SR", _("Seller")
        CUSTOMER = "CR", _("Customer")
    profile_photo = models.ImageField()
    role = models.CharField(max_length=30, choices=RoleChoices.choices)


    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        if self.role == self.RoleChoices.SELLER:
            group = Group.objects.get(name="sellers")
            group.user_set.add(self)
        elif self.role == self.RoleChoices.CUSTOMER:
            group = Group.objects.get(name="customers")
            group.user_set.add(self)
        else:
            Group.objects.get(name="admin").user_set.add(self)


class Departement(models.Model):
    name = models.CharField(max_length=50)
    description = models.CharField(max_length=300)
    responsable = models.CharField(max_length=30)
    date_added = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['date_added']

    def __str__(self):
        return self.name


class Category(models.Model):
    name = models.CharField(max_length=50)
    description = models.CharField(max_length=300, null=True)
    departement = ForeignKey(
            Departement, related_name='categories', on_delete=models.CASCADE, null=True)
    image = models.ImageField(upload_to="image", null=True)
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
    name = models.CharField(max_length=50, null=True)
    description = models.TextField()
    price = models.IntegerField()
    category = ForeignKey(
            Category, related_name='products', related_query_name='product', on_delete=models.CASCADE)
    image = models.ImageField(upload_to="image")
    date_added = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['date_added']

    def __str__(self):
        return self.name

    def call_external_api(self, method, url):
        return requests.request(method, url)

    @property
    def ecoscore(self):
        response = self.call_external_api('GET',
                                          'https://world.openfoodfacts.org/api/v0/product/3229820787015.json')
        if response.status_code == 200:
            return response.json()['product']['ecoscore_grade']

