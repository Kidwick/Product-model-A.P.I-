from django.contrib import admin
from django.urls import path
from products import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('add-product/', views.add_product),
    path('products/', views.all_products),
]