from django.shortcuts import render, get_object_or_404
from .models import Product


def home(request):
    products = Product.objects.all()[:3]
    return render(request, 'shop/home.html', {'products': products})


def catalogue(request):
    products = Product.objects.all()

    q = request.GET.get('q', '')
    category = request.GET.get('category', '')
    min_price = request.GET.get('min_price', '')
    max_price = request.GET.get('max_price', '')

    if q:
        products = products.filter(name__icontains=q)
    if category:
        products = products.filter(category=category)
    if min_price:
        products = products.filter(price__gte=min_price)
    if max_price:
        products = products.filter(price__lte=max_price)

    return render(request, 'shop/catalogue.html', {
        'products': products,
        'categories': Product.CATEGORIES,
        'q': q,
        'category': category,
        'min_price': min_price,
        'max_price': max_price,
    })


def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'shop/product_detail.html', {'product': product})
