from django.contrib import admin
from apps.main.models import Contact, Workers, Comments, ContactFuter, ActivitySection, ActivityStat, TelegramLink, NavbarFotoSlides


# Register your models here.


@admin.register(ContactFuter)
class ContactFuterAdmin(admin.ModelAdmin):
    list_display = ['name', 'phone', 'email', 'created_at']
    list_filter = ['created_at']


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('id', 'full_name', 'phone_number', 'reason', 'message')


@admin.register(Workers)
class WorkersAdmin(admin.ModelAdmin):
    list_display = ['name', 'work']
    list_filter = ['created_at']


@admin.register(Comments)
class CommentsAdmin(admin.ModelAdmin):
    list_display = ['username', 'mark']
    list_filter = ['mark']


@admin.register(ActivitySection)
class ActivitySectionAdmin(admin.ModelAdmin):
    list_display = ("__str__",)

@admin.register(ActivityStat)
class ActivityStatAdmin(admin.ModelAdmin):
    list_display  = ("number", "label", "order")
    list_editable = ("order",)

@admin.register(TelegramLink)
class TelegramLinkAdmin(admin.ModelAdmin):
    list_display = ("link",)


@admin.register(NavbarFotoSlides)
class NavbarFotoSlidesAdmin(admin.ModelAdmin):
    list_display = ("title", "created_at")
    