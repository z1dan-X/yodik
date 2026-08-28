from django.urls import path
from . import views

app_name = 'main'

urlpatterns = [
    path('home/', views.show_home_page, name='home'),
    path('contacts/', views.show_contacts_page, name='contacts'),
    path('about_us/', views.show_about_us_page, name='about_us'),
    path('services/', views.show_services_page, name='services'),
    path('success/', views.show_success_page, name='success'),
]