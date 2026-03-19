from django.shortcuts import render, redirect
from .models import Product

# ➕ Product Add Form
def add_product(request):
    if request.method == 'POST':
        Product.objects.create(
            name=request.POST['name'],
            description=request.POST['description'],
            color=request.POST['color'],
            quantity=request.POST['quantity'],
            price=request.POST['price'],
            category=request.POST['category']
        )
        return redirect('product_list')

    return render(request, 'add_product.html')


# 📦 Show Products
def product_list(request):
    products = Product.objects.all()
    return render(request, 'product_list.html', {'products': products})


# 🛒 Add to Cart (SESSION)
def add_to_cart(request, product_id):
    cart = request.session.get('cart', {})

    product_id = str(product_id)

    if product_id in cart:
        cart[product_id] += 1
    else:
        cart[product_id] = 1

    request.session['cart'] = cart

    return redirect('cart')


# 🧺 View Cart
def view_cart(request):
    cart = request.session.get('cart', {})
    products = []
    total = 0

    for pid, qty in cart.items():
        product = Product.objects.get(id=pid)
        product.total_price = product.price * qty
        product.qty = qty
        total += product.total_price
        products.append(product)

    return render(request, 'cart.html', {
        'products': products,
        'total': total
    })