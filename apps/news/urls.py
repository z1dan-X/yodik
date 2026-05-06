from django.urls import path
from . import views

app_name = 'news'

urlpatterns = [
    path('', views.show_news_page, name='news'),
    path('detail/<slug:slug>/', views.show_post_detail_page, name='post-detail'),
]