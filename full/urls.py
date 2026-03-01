from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('api/init/', views.api_init, name='api_init'),
    path('api/place-order/', views.place_order, name='place_order'),
    path('api/seller-apply/', views.seller_apply, name='seller_apply'),
]
