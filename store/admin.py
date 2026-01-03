from django.contrib import admin
from .models import (
    Category,
    Product,
    ProductSpecification,
    Color,
    News,
    Video
)


class ProductSpecificationInline(admin.TabularInline):
    model = ProductSpecification
    extra = 1


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'category')
    list_filter = ('category',)
    search_fields = ('name',)
    inlines = [ProductSpecificationInline]
    filter_horizontal = ('colors',)


admin.site.register(Category)
admin.site.register(Color)
admin.site.register(News)
admin.site.register(Video)
