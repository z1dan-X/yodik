from django.db import models
from apps.common.models import BaseTimedModel
import re
# Create your models here.


class BlogVideo(BaseTimedModel):
    title = models.CharField(max_length=100, verbose_name='Название')
    description = models.CharField(max_length=200, verbose_name='Описание')
    url = models.TextField(verbose_name='Ссылка на Instagram')
    preview = models.ImageField(upload_to='video_previews/', verbose_name='Превью', blank=True)

    def __str__(self):
        return f'{self.title}: {self.description}'

    def get_embed_url(self):
        return self.url.rstrip('/') + '/embed/'

    def get_thumbnail(self):
        import re
        match = re.search(r'instagram\.com/(?:p|reel)/([A-Za-z0-9_-]+)', self.url)
        if match:
            shortcode = match.group(1)
            return f'https://www.instagram.com/p/{shortcode}/media/?size=l'
        return ''

    class Meta:
        verbose_name = 'Видео для блога'
        verbose_name_plural = 'Видео для блога'