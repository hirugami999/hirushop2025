from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),

    path("category/<int:category_id>/", views.category_products, name="category_products"),
    path("product/<int:product_id>/", views.product_detail, name="product_detail"),

    path("cart/", views.cart_view, name="cart_view"),
    path("add-to-cart/<int:product_id>/", views.add_to_cart, name="add_to_cart"),
    path("remove-from-cart/<int:product_id>/", views.remove_from_cart, name="remove_from_cart"),

    # 🧾 Статические страницы
    path("about/", views.about, name="about"),
    path("cooperation/", views.cooperation, name="cooperation"),
    path("support/", views.support, name="support"),
    path("selection-help/", views.selection_help, name="selection_help"),
    path("delivery-payment/", views.delivery_payment, name="delivery_payment"),
    path("offer/", views.offer, name="offer"),
    path("privacy/", views.privacy, name="privacy"),
    path("refunds/", views.refunds, name="refunds"),

    # 💳 Фейковая покупка
    path("checkout/", views.fake_checkout, name="fake_checkout"),
]
