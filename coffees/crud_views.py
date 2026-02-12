from django.shortcuts import render, redirect, get_object_or_404
from.models import Coffee 
from.forms import CoffeeForm
from decimal import Decimal, InvalidOperation

def coffee_list(request):
    coffees = Coffee.objects.all().order_by('-created_at')
    return render(request,  "coffee_list.html",  {"coffees": coffees})

def add_coffee(request):
    if request.method == "POST":
        form = CoffeeForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("coffee_list")
    else:
        form = CoffeeForm()
    return render(request, "add_coffee.html",  {"form": form})

def coffee_detail(request, coffee_id):
    coffee = Coffee.objects.get(id=coffee_id)
    return render(request,  "coffee_detail.html",  {"coffee": coffee})

def update_coffee(request, coffee_id):
    coffee = get_object_or_404(Coffee, id=coffee_id)
    if request.method == "POST":
        form = CoffeeForm(request.POST, request.FILES, instance=coffee)
        if form.is_valid():
            form.save()
            return redirect("coffee_list")
    else:
        form = CoffeeForm(instance=coffee)
    return render(request,  "update_coffee.html",  {"form": form})

def delete_coffee(request, coffee_id):
    coffee = get_object_or_404(Coffee, id=coffee_id)
    if request.method == "POST":
        coffee.delete()
        return redirect("coffee_list")
    return render(request,  "delete_coffee.html",  {"coffee": coffee})


def template_demo(request):
    """Demo view showing templates, CSS and discount calculation.

    Accepts optional GET params `price` and `percent` to compute discount.
    """
    coffees = Coffee.objects.all().order_by('-created_at')[:8]
    price = request.GET.get('price')
    percent = request.GET.get('percent')
    discount_amount = None
    final_price = None
    try:
        if price is not None and percent is not None and price != '' and percent != '':
            p = Decimal(price)
            pct = Decimal(percent)
            discount_amount = (p * pct / Decimal('100')).quantize(Decimal('0.01'))
            final_price = (p - discount_amount).quantize(Decimal('0.01'))
    except (InvalidOperation, ValueError):
        discount_amount = None
        final_price = None

    return render(request, 'coffees/home.html', {
        'coffees': coffees,
        'price': price,
        'percent': percent,
        'discount_amount': discount_amount,
        'final_price': final_price,
    })

