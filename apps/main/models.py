from django.db import models
from apps.common.models import BaseTimedModel

# Create your models here.


class Contact(BaseTimedModel):
    class Reason(models.TextChoices):
        PURCHASE = 'purchase', 'Закупки'
        SALES = 'sales', 'Продажи'
        OTHER = 'other', 'Другое'

    full_name = models.CharField(max_length=100, verbose_name='ФИО')
    phone_number = models.CharField(max_length=20, verbose_name='Телефон')
    email = models.EmailField(verbose_name='Электронная почта')
    reason = models.CharField(
        max_length=20,
        choices=Reason.choices,
        verbose_name='Причина обращения'
    )
    message = models.TextField(
        blank=True,
        verbose_name='Сообщение',
        help_text='Заполняется при выборе причины'
    )
    agreed = models.BooleanField(default=False, verbose_name='Согласие')

    class Meta:
        verbose_name = 'Обращение'
        verbose_name_plural = 'Обращения'


class ContactFuter(BaseTimedModel):
    name = models.CharField(max_length=100, verbose_name='Ф.И.О')
    phone = models.CharField(max_length=20, verbose_name='Телефон номер')
    email = models.EmailField(blank=True, verbose_name='Почта')
    message = models.TextField(blank=True, verbose_name='Письмо')

    def __str__(self):
        return f'{self.name}: {self.phone}-{self.email}'

    class Meta:
        verbose_name = 'Контакт'
        verbose_name_plural = 'Контакты'


class Workers(BaseTimedModel):
    name = models.CharField(max_length=150, verbose_name='Имя фамилия')
    work = models.CharField(max_length=100, verbose_name='Работа')
    image = models.ImageField(upload_to='workers/img/', verbose_name='Фотография работника')

    def __str__(self):
        return f'{self.name}: {self.work}'

    class Meta:
        verbose_name = 'Работник'
        verbose_name_plural = 'Работники'


class Comments(BaseTimedModel):
    mark = models.IntegerField(verbose_name='Оценка 0-5')
    username = models.CharField(max_length=50, verbose_name='Пользователь')
    comment = models.TextField(verbose_name='Комментарий')

    def __str__(self):
        return f'{self.username}: {self.mark}'

    class Meta:
        verbose_name = 'Комментарий'
        verbose_name_plural = 'Комментарии'





class ActivitySection(BaseTimedModel):
    description = models.TextField("Описание")

    class Meta:
        verbose_name = "Основная деятельность"
        verbose_name_plural = "Основная деятельность"

    def __str__(self):
        return "Текст секции"


class ActivityStat(BaseTimedModel):
    number = models.CharField("Цифра", max_length=50)
    label  = models.CharField("Подпись", max_length=100)
    order  = models.PositiveIntegerField("Порядок", default=0)

    class Meta:
        verbose_name = "Статистика"
        verbose_name_plural = "Статистика"
        ordering = ["order"]

    def __str__(self):
        return f"{self.number} — {self.label}"


class TelegramLink(BaseTimedModel):
    link = models.URLField(verbose_name='Ссылка на переход')

    class Meta:
        verbose_name = 'Ссылка на переход'
        verbose_name_plural = 'Ссылки на переходы'


class NavbarFotoSlides(BaseTimedModel):
    title = models.CharField(max_length=100, verbose_name='Заголовок')
    subtitle = models.CharField(max_length=100, verbose_name='Подзаголовок')
    image = models.ImageField(upload_to='navbar_foto/slides/img/', verbose_name='Изображение')
    first_button_text = models.CharField(max_length=100, null=True, blank=True, verbose_name='Текст первой кнопки', help_text='Связаться с нами по умолчанию')
    first_button_link = models.URLField(null=True, blank=True, verbose_name='Ссылка на переход первой кнопки')
    second_button_text = models.CharField(null=True, blank=True, max_length=100, verbose_name='Текст второй кнопки', help_text='Посмотреть каталог по умолчанию')
    second_button_link = models.URLField(null=True, blank=True, verbose_name='Ссылка на переход второй кнопки')

    class Meta:
        verbose_name = 'Слайд Навбара'
        verbose_name_plural = 'Слайды Навбара'

    def __str__(self):
        return f'{self.title}: {self.subtitle}'


class OurPartners(BaseTimedModel):
    title = models.CharField(max_length=50, verbose_name='Название партнера')
    logo = models.ImageField(upload_to='partner_logo/', verbose_name='Логотип партнера')

    class Meta:
        verbose_name = 'Партнер'
        verbose_name_plural = 'Партнеры'

    def __str__(self):
        return f'{self.title}'


class ContactsPagePhoto(BaseTimedModel):
    image = models.ImageField(upload_to='contacts_photo/', verbose_name='Фото офиса на странице контактов')

    class Meta:
        verbose_name = 'Фото для контактов'
        verbose_name_plural = 'Фото для контактов'