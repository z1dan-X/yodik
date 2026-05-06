from django.contrib import admin
from .models import BlogVideo

# Register your models here.


@admin.register(BlogVideo)
class BlogVideoAdmin(admin.ModelAdmin):
    list_display = ['title', 'created_at']
