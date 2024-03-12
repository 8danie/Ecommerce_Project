from django.contrib import admin
from . models import Departement, Category, Product, User

# Register your models here.


class AdminDepartement(admin.ModelAdmin):
    list_display = ('name', 'description', 'responsable', 'date_added')
    list_filter = ['is_active']


class AdminCategory(admin.ModelAdmin):
    list_display = ('name', 'description', 'departement', 'date_added')
    list_filter = ['is_active']


class AdminProduct(admin.ModelAdmin):
    list_display = ('name', 'description', 'price', 'category', 'date_added')
    list_filter = ['is_active']


admin.site.register(User)
admin.site.register(Departement, AdminDepartement)
admin.site.register(Category, AdminCategory)
admin.site.register(Product, AdminProduct)
