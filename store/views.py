from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages

from .models import Product, Category, News, Video


# ==============================
# 🏠 Главная страница
# ==============================
def index(request):
    products = Product.objects.all()
    videos = Video.objects.filter(is_active=True)

    q = request.GET.get("q")
    if q:
        products = products.filter(name__icontains=q)

    return render(request, "store/index.html", {
        "products": products,
        "videos": videos,
    })


# ==============================
# 📂 Товары по категории
# ==============================
def category_products(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    products = Product.objects.filter(category=category)

    return render(request, "store/category_products.html", {
        "category": category,
        "products": products,
    })


# ==============================
# 📄 Страница товара
# ==============================
def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    return render(request, "store/product_detail.html", {
        "product": product,
    })


# ==============================
# 🛒 Корзина
# ==============================
def cart_view(request):
    cart = request.session.get("cart", {})
    items = []
    total = 0

    for product_id, quantity in cart.items():
        product = get_object_or_404(Product, id=int(product_id))
        subtotal = product.price * quantity
        total += subtotal

        items.append({
            "product": product,
            "quantity": quantity,
            "subtotal": subtotal
        })

    return render(request, "store/cart.html", {
        "cart_items": items,
        "total": total
    })


def add_to_cart(request, product_id):
    cart = request.session.get("cart", {})
    cart[str(product_id)] = cart.get(str(product_id), 0) + 1
    request.session["cart"] = cart
    return redirect("cart_view")


def remove_from_cart(request, product_id):
    cart = request.session.get("cart", {})
    cart.pop(str(product_id), None)
    request.session["cart"] = cart
    return redirect("cart_view")


# ==============================
# 💳 ФЕЙК-ОПЛАТА 
# ==============================
def fake_checkout(request):
    request.session["cart"] = {}

    messages.success(
        request,
        "✅ Заказ оформлен! Оплата временно недоступна (демонстрационный режим)."
    )

    return render(request, "store/fake_checkout.html")


# ==============================
# 📄 Статические страницы
# ==============================
from django.shortcuts import render

def about(request):
    return render(request, "store/about.html")

def cooperation(request):
    return render(request, "store/cooperation.html")

def support(request):
    return render(request, "store/support.html")

def selection_help(request):
    return render(request, "store/selection_help.html")

def delivery_payment(request):
    return render(request, "store/delivery_payment.html")

def offer(request):
    return render(request, "store/offer.html")

def privacy(request):
    return render(request, "store/privacy.html")

def refunds(request):
    return render(request, "store/refunds.html")

def fake_checkout(request):
    return render(request, "store/fake_checkout.html")

