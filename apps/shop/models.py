from django.db import models
from apps.common.models import BaseTimedModel

# Create your models here.

class Category(BaseTimedModel):
    title = models.CharField(max_length=50, verbose_name='Заголовок')
    slug = models.SlugField(max_length=50, unique=True, help_text='Не заполнять — заполняется автоматически')

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'


class Product(BaseTimedModel):
    title = models.CharField(max_length=50, verbose_name='Заголовок')
    slug = models.SlugField(max_length=50, unique=True, help_text='Не заполнять — заполняется автоматически')
    preview = models.ImageField(upload_to='products/previews/', verbose_name='Превью', null=True, blank=True)
    description = models.TextField(max_length=200, verbose_name='Описание')
    category = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name='Категория', related_name='products')
    develops_per_day = models.IntegerField(default=0, verbose_name='Производится каждый день')
    price_per_kg = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0,
        verbose_name='Цена за 1 кг (сум)'
    )

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Продукт'
        verbose_name_plural = 'Продукты'

class ProductImage(BaseTimedModel):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='images', verbose_name='Продукт')
    image = models.ImageField(upload_to='products/photos/', verbose_name='Изображение')

    class Meta:
        verbose_name = 'Изображение продукта'
        verbose_name_plural = 'Изображения продукта'


class Order(BaseTimedModel):
    STATUS_CHOICES = (
        ('new', 'Новая заявка'),
        ('process', 'В обработке'),
        ('done', 'Завершена'),
        ('cancel', 'Отменена'),
    )

    product = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True, verbose_name='Товар')
    phone_number = models.CharField(max_length=20, verbose_name='Телефон клиента')

    # Сюда будем сохранять все размеры текстом (например: "Высота: 100, Длина: 100, Слои: 1")
    parameters = models.TextField(verbose_name='Параметры расчета', blank=True)

    total_price = models.DecimalField(max_digits=12, decimal_places=2, default=0, verbose_name='Итоговая сумма')

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new', verbose_name='Статус')

    class Meta:
        verbose_name = 'Заявка'
        verbose_name_plural = 'Заявки'
        ordering = ['-created_at']



class CategoryPhone(models.Model):
    category = models.OneToOneField(
        Category,
        on_delete=models.CASCADE,
        related_name='phone_info'
    )
    phone = models.CharField("Номер телефона", max_length=20)

    class Meta:
        verbose_name = "Телефон категории"
        verbose_name_plural = "Телефоны категорий"

    def __str__(self):
        return self.phone