from django.contrib import admin
from .models import Category, Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "price", "available", "created")
    list_filter = ("available", "created", "category")
    search_fields = ("name",)
    # prepopulated_fields = {"slug": ("name",)}

admin.site.register(Category)
