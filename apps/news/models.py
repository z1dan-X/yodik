from django.db import models
from apps.common.models import BaseTimedModel

# Create your models here.


class Post(BaseTimedModel):
    title = models.CharField(max_length=70, verbose_name='Заголовок')
    slug = models.SlugField(max_length=70, help_text='Заполняется автоматически')
    short_description = models.TextField(max_length=200, verbose_name='Короткое описание')
    description = models.TextField(verbose_name='Полное описание')
    image = models.ImageField(upload_to='news/images/', verbose_name='Изображение')

    class Meta:
        verbose_name = 'Пост'
        verbose_name_plural = 'Посты'
