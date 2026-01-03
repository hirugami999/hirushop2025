from django.shortcuts import render, get_object_or_404, redirect
from .models import Product, Category, News


# ==============================
# 🏠 Главная страница (поиск + фильтры + сортировка + новости)
# ==============================
def index(request):
    products = Product.objects.all()

    # 🔍 Поиск
    q = request.GET.get('q')
    if q:
        products = products.filter(name__icontains=q)

    # 🗂 Фильтр категории
    category = request.GET.get('category')
    if category:
        products = products.filter(category_id=category)

    # 💰 Фильтр цены
    price_from = request.GET.get('price_from')
    price_to = request.GET.get('price_to')
    if price_from:
        products = products.filter(price__gte=price_from)
    if price_to:
        products = products.filter(price__lte=price_to)

    # 🔄 Сортировка
    sort = request.GET.get('sort')
    if sort == "price_asc":
        products = products.order_by("price")
    elif sort == "price_desc":
        products = products.order_by("-price")
    elif sort == "name_asc":
        products = products.order_by("name")
    elif sort == "name_desc":
        products = products.order_by("-name")
    elif sort == "newest":
        products = products.order_by("-id")

    # 📰 Новости
    news = News.objects.order_by('-created_at')[:10]

    return render(request, "store/index.html", {
        "products": products,
        "news": news,
    })


# ==============================
# 📂 Товары категории
# ==============================
def category_products(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    products = Product.objects.filter(category=category)

    return render(request, 'store/category_products.html', {
        'category': category,
        'products': products,
    })


# ==============================
# 📄 Страница товара
# ==============================
def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    return render(request, 'store/product_detail.html', {
        'product': product,
    })


# ==============================
# 🛒 Корзина
# ==============================
def cart_view(request):
    cart = request.session.get('cart', {})
    items = []
    total = 0

    for product_id, quantity in cart.items():
        product = get_object_or_404(Product, id=int(product_id))
        subtotal = product.price * quantity
        total += subtotal

        items.append({
            'product': product,
            'quantity': quantity,
            'subtotal': subtotal
        })

    return render(request, 'store/cart.html', {
        'cart_items': items,
        'total': total
    })


def add_to_cart(request, product_id):
    cart = request.session.get('cart', {})
    cart[str(product_id)] = cart.get(str(product_id), 0) + 1
    request.session['cart'] = cart
    return redirect('cart_view')


def remove_from_cart(request, product_id):
    cart = request.session.get('cart', {})
    product_id = str(product_id)

    if product_id in cart:
        del cart[product_id]
        request.session['cart'] = cart

    return redirect('cart_view')


# ==============================
# 📄 Статические страницы
# ==============================
def about(request):
    return render(request, 'store/about.html')


def cooperation(request):
    return render(request, 'store/cooperation.html')


def support(request):
    return render(request, 'store/support.html')


def selection_help(request):
    return render(request, 'store/selection_help.html')


def delivery_payment(request):
    return render(request, 'store/delivery_payment.html')


def offer(request):
    return render(request, 'store/offer.html')


def privacy(request):
    return render(request, 'store/privacy.html')


def refunds(request):
    return render(request, 'store/refunds.html')
