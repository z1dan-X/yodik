from django.db import models
from apps.common.models import BaseTimedModel
import re
# Create your models here.


from django.db import models
import re


class BlogVideo(BaseTimedModel):

    ICON_CHOICES = [
        ('instagram', 'Instagram'),
        ('youtube', 'YouTube'),
        ('custom', 'Своя иконка'),
    ]

    title = models.CharField(
        max_length=100,
        verbose_name='Название'
    )

    description = models.CharField(
        max_length=200,
        verbose_name='Описание'
    )

    url = models.TextField(
        verbose_name='Ссылка на видео'
    )

    preview = models.ImageField(
        upload_to='video_previews/',
        verbose_name='Превью',
        blank=True
    )

    icon_type = models.CharField(
        max_length=20,
        choices=ICON_CHOICES,
        default='instagram',
        verbose_name='Иконка'
    )

    custom_icon = models.ImageField(
        upload_to='video_icons/',
        verbose_name='Своя иконка',
        blank=True,
        null=True
    )

    def __str__(self):
        return f'{self.title}: {self.description}'

    def get_embed_url(self):
        return self.url.rstrip('/') + '/embed/'

    def get_thumbnail(self):
        match = re.search(
            r'instagram\.com/(?:p|reel)/([A-Za-z0-9_-]+)',
            self.url
        )

        if match:
            shortcode = match.group(1)
            return f'https://www.instagram.com/p/{shortcode}/media/?size=l'

        return ''

    def get_icon(self):
        if self.icon_type == 'instagram':
            return '/static/images/instagram.png'

        if self.icon_type == 'youtube':
            return '/static/images/youtube.png'

        if self.icon_type == 'custom' and self.custom_icon:
            return self.custom_icon.url

        return ''

    class Meta:
        verbose_name = 'Видео для блога'
        verbose_name_plural = 'Видео для блога'