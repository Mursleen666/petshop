from django.urls import path
from . import views

urlpatterns = [
    # Dashboard
    path('', views.home, name='home'),

    # Pets
    path('pets/', views.pet_list, name='pet_list'),
    path('pets/add/', views.pet_add, name='pet_add'),
    path('pets/edit/<int:id>/', views.pet_edit, name='pet_edit'),
    path('pets/delete/<int:id>/', views.pet_delete, name='pet_delete'),

    # Products
    path('products/', views.product_list, name='product_list'),
    path('products/add/', views.product_add, name='product_add'),
    path('products/edit/<int:id>/', views.product_edit, name='product_edit'),
    path('products/delete/<int:id>/', views.product_delete, name='product_delete'),

    # Customers
    path('customers/', views.customer_list, name='customer_list'),
    path('customers/add/', views.customer_add, name='customer_add'),
    path('customers/edit/<int:id>/', views.customer_edit, name='customer_edit'),
    path('customers/delete/<int:id>/', views.customer_delete, name='customer_delete'),

    # Orders
    path('orders/', views.order_list, name='order_list'),
    path('orders/add/', views.order_add, name='order_add'),
    path('orders/edit/<int:id>/', views.order_edit, name='order_edit'),
    path('orders/delete/<int:id>/', views.order_delete, name='order_delete'),
    path('orders/<int:id>/', views.order_detail, name='order_detail'),

    # Categories
    path('categories/', views.category_list, name='category_list'),
    path('categories/add/', views.category_add, name='category_add'),
    path('categories/edit/<int:id>/', views.category_edit, name='category_edit'),
    path('categories/delete/<int:id>/', views.category_delete, name='category_delete'),
]
