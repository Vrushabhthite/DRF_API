from django.contrib import admin

# Register your models here.
from .models import Product

admin.site.register(Product)

class ProductAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'price', 'is_active', 'created_at')
    list_filter = ('is_active',)
    search_fields = ('name',)