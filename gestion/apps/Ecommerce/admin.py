from django.contrib import admin
from . models import Category, Product, User

# Register your models here.


class AdminCategory(admin.ModelAdmin):
    list_display = ('name', 'date_added')


class AdminProduct(admin.ModelAdmin):
    list_display = ('title', 'price', 'category', 'date_added')
    list_filter = ['is_active', 'in_stock']


admin.site.register(User)
admin.site.register(Category, AdminCategory)
admin.site.register(Product, AdminProduct)
