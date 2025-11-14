from .models import Category

def categories_context(request):
    """Добавляет список категорий в контекст всех шаблонов"""
    categories = Category.objects.all()
    return {'categories': categories}
def cart_context(request):
    """Добавляет корзину и количество товаров во все шаблоны"""
    cart = request.session.get('cart', {})
    total_items = sum(cart.values())
    return {'cart_items_count': total_items}

