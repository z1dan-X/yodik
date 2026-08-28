from django.utils.html import format_html, mark_safe
from django.contrib import admin
from apps.shop.models import Category, Product, ProductImage, Order, CategoryPhone


# Register your models here.

class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('title',)}
    inlines = [ProductImageInline]
    list_display = ('id', 'title', 'category', 'price_per_kg', 'created_at')


class CategoryPhoneInline(admin.StackedInline):
    model = CategoryPhone
    extra = 1
    max_num = 1


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('title',)}
    list_display = ('id', 'title', 'created_at')
    inlines = [CategoryPhoneInline]


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'colored_status', 'phone_number', 'product', 'pretty_parameters', 'total_price', 'created_at')
    list_filter = ('status',)
    readonly_fields = ('created_at',)

    @admin.display(description='Статус')
    def colored_status(self, obj):
        colors = {
            'new': '#e67e22',
            'process': '#2980b9',
            'done': '#27ae60',
            'cancel': '#e74c3c',
        }
        labels = dict(Order.STATUS_CHOICES)
        color = colors.get(obj.status, '#999')
        return format_html(
            '<span style="color:{}; font-weight:bold;">{}</span>',
            color, labels.get(obj.status, obj.status)
        )

    @admin.display(description='Параметры')
    def pretty_parameters(self, obj):
        mapping = {'H': 'Высота', 'L': 'Длина', 'W': 'Ширина', 'Сл': 'Слоёв'}
        parts = obj.parameters.split(',')
        rows = []
        for part in parts:
            part = part.strip()
            if ':' in part:
                key, val = part.split(':', 1)
                key = key.strip()
                label = mapping.get(key, key)
                rows.append(f'<b>{label}:</b> {val.strip()}')
        return mark_safe('<br>'.join(rows)) if rows else obj.parameters



