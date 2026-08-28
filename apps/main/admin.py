from django.contrib import admin
from apps.main.models import Contact, Workers, Comments, ContactFuter, ActivitySection, ActivityStat, TelegramLink, NavbarFotoSlides, OurPartners, ContactsPagePhoto
from django.utils.html import format_html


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


@admin.register(OurPartners)
class OurPartnersAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "created_at")

    def logo_preview(self, obj):
        if not obj.logo:
            return "—"
        return format_html(
            '<img src="{}" style="height:40px;object-fit:contain;">',
            obj.logo.url,
        )
    logo_preview.short_description = "Логотип"


@admin.register(ContactsPagePhoto)
class ContactsPagePhotoAdmin(admin.ModelAdmin):
    list_display = ("id", "created_at")
    list_filter = ("created_at",)

    