from django.shortcuts import render , redirect
from .forms import CartForm
from .models import Cart

# Create your views here.


def home(request):
    return render(request, 'index.html')

def add_to_cart(request):
    if request.method == 'POST':
        form = CartForm(request.POST)
        if form.is_valid():
            form.save()

            all_data = Cart.objects.all()   # 👈 ALL RECORDS

            return render(request, 'cart_success.html', {'data': all_data})
    else:
        form = CartForm()

    return render(request, 'cart_form.html', {'form': form})