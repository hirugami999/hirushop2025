from django.urls import path, include
from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('product/<int:product_id>/', views.product_detail, name='product_detail'),
    path('category/<int:category_id>/', views.category_products, name='category_products'),
    path('cart/', views.cart_view, name='cart_view'),
    path('cart/add/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/remove/<int:product_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('about/', views.about, name='about'),
    path('cooperation/', views.cooperation, name='cooperation'),
    path('support/', views.support, name='support'),
    path('selection/', views.selection_help, name='selection_help'),
    path('delivery/', views.delivery_payment, name='delivery_payment'),
    path('offer/', views.offer, name='offer'),
    path('privacy/', views.privacy, name='privacy'),
    path('refunds/', views.refunds, name='refunds'),
    path("accounts/", include("accounts.urls")),






]
