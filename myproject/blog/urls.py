from django.urls import path
from . import views
urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('productid/<int:product_id>/', views.get_product, name='get_product'),
    path('productname/<str:product_name>/', views.get_product_name, name='get_product_name'),
    path('productdetails/<int:product_id>/<str:product_name>/', views.get_details, name='get_details'),
    path('page/', views.get_page, name='get_page')
]