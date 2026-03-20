from django.shortcuts import render, redirect, get_object_or_404
from .models import Product, Order
import razorpay

client = razorpay.Client(auth=("rzp_test_STMwTA1MnThO6b", "9wikp86j1b6DCM75cNdSXKRi"))


# ADD PRODUCT
def add_product(request):
    if request.method == "POST":
        name = request.POST.get('name')
        price = request.POST.get('price')
        quantity = request.POST.get('quantity')
        category = request.POST.get('category')
        description = request.POST.get('description')
        image = request.FILES.get('image')

        Product.objects.create(
            name=name,
            price=price,
            quantity=quantity,
            category=category,
            description=description,
            image=image
        )

        return redirect('product_list')

    return render(request, 'add_product.html')


# SHOW PRODUCTS
def product_list(request):
    products = Product.objects.all()
    return render(request, 'product_list.html', {'products': products})


# CART (simple)
def cart(request):
    product_id = request.GET.get('id')
    product = get_object_or_404(Product, id=product_id)
    return render(request, 'cart.html', {'product': product})


# PAYMENT
def payment(request, id):
    product = get_object_or_404(Product, id=id)
    amount = int(product.price) * 100

    # print("PRICE:", product.price)
    # print("AMOUNT:", amount)

    order = client.order.create({
        "amount": amount,
        "currency": "INR",
        "payment_capture": "1"
    })

    order_obj = Order.objects.create(
        product=product,
        amount=product.price
    )
  
    return render(request, 'payment.html', {
        'product': product,
        'order_id': order['id'],
        'amount': amount,
        'razorpay_key': "rzp_test_STMwTA1MnThO6b"
    })