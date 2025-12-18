from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('item_details', views.item_details, name='item_details'),
    path('cart', views.cart, name='cart'),
] 
