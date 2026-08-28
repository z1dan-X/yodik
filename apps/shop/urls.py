from django.urls import path
from . import views

app_name = 'shop'

urlpatterns = [
    path('', views.show_categories_page, name='catalog'),

    path('create-order/', views.create_order_ajax, name='create_order'),

    path(
        'product-detail/<slug:slug>/',
        views.show_product_detail_page,
        name='product_detail'
    ),

    path(
        'category/<slug:slug>/',
        views.show_categories_page,
        name='categories_catalog'
    ),
]
