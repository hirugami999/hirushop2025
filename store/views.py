from django.shortcuts import render, get_object_or_404  
# render — функция для отображения HTML-шаблонов
# get_object_or_404 — возвращает объект из базы или ошибку 404, если объект не найден

from .models import Product  
# Импортируем модель Product, чтобы получать данные о товарах из базы данных

# 🛒 Страница конкретного товара
def product_detail(request, product_id):
    # Пытаемся получить товар по его ID (product_id)
    # Если товара с таким ID нет — автоматически покажется страница 404
    product = get_object_or_404(Product, pk=product_id)

    # Отображаем шаблон 'store/product_detail.html' и передаём туда товар
    return render(request, 'store/product_detail.html', {'product': product})

from django.shortcuts import render, get_object_or_404
from .models import Product, Category

from django.shortcuts import render
from .models import Product, Category

def index(request):
    products = Product.objects.all()

    # поиск
    q = request.GET.get('q')
    if q:
        products = products.filter(name__icontains=q)

    # фильтр категории
    category = request.GET.get('category')
    if category:
        products = products.filter(category_id=category)

    # фильтр цены
    price_from = request.GET.get('price_from')
    price_to = request.GET.get('price_to')

    if price_from:
        products = products.filter(price__gte=price_from)
    if price_to:
        products = products.filter(price__lte=price_to)

    # сортировка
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

    categories = Category.objects.all()

    return render(request, "store/index.html", {
        "products": products,
        "categories": categories,
    })


from django.shortcuts import render, get_object_or_404
from .models import Product, Category



def category_products(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    products = Product.objects.filter(category=category)
    categories = Category.objects.all()
    return render(request, 'store/category_products.html', {
        'category': category,
        'products': products,
        'categories': categories
    })


def product_detail(request, product_id):
    product = get_object_or_404(Product, pk=product_id)
    categories = Category.objects.all()
    return render(request, 'store/product_detail.html', {
        'product': product,
        'categories': categories
    })


from django.shortcuts import render, redirect, get_object_or_404
from .models import Product, Category

# ✅ Добавляем корзину через сессии
def cart_view(request):
    categories = Category.objects.all()
    cart = request.session.get('cart', {})

    products = []
    total = 0
    for product_id, quantity in cart.items():
        product = get_object_or_404(Product, id=product_id)
        subtotal = product.price * quantity
        total += subtotal
        products.append({
            'product': product,
            'quantity': quantity,
            'subtotal': subtotal
        })

    return render(request, 'store/cart.html', {
        'categories': categories,
        'cart_items': products,
        'total': total
    })


def add_to_cart(request, product_id):
    cart = request.session.get('cart', {})
    cart[str(product_id)] = cart.get(str(product_id), 0) + 1
    request.session['cart'] = cart
    return redirect('cart_view')


def remove_from_cart(request, product_id):
    cart = request.session.get('cart', {})
    if str(product_id) in cart:
        del cart[str(product_id)]
        request.session['cart'] = cart
    return redirect('cart_view')

from django.shortcuts import render
from .models import Product






# Create your views here.
# (Эта строка создаётся Django автоматически — можно оставить или удалить)
