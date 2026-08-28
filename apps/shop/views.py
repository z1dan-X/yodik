import re
from django.shortcuts import render, redirect
from django.http import JsonResponse
from apps.shop.models import Category, Product, Order
from apps.main.forms import ContactFuterForm


# Create your views here.

def show_categories_page(request, slug=None):
    categories = Category.objects.all()
    if slug:
        category = Category.objects.get(slug=slug)
        products = Product.objects.filter(category=category)
    else:
        category = "Все"
        products = Product.objects.all()

    form = ContactFuterForm()

    if request.method == 'POST':
        form = ContactFuterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('main:home')
        else:
            form = ContactFuterForm()

    context = {
        'categories': categories,
        'products': products,
        'category': category,
        'active_category': category,
        'form': form
    }

    return render(request, 'categories.html', context)


def show_product_detail_page(request, slug):
    product = Product.objects.get(slug=slug)
    related_products = Product.objects.filter(category=product.category).exclude(id=product.id)

    if request.method == 'POST':
        form = ContactFuterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('main:home')
    else:
        form = ContactFuterForm()

    context = {
        'product': product,
        'related_products': related_products,
        'form': form
    }

    return render(request, 'product_detail.html', context)


def create_order_ajax(request):
    if request.method == 'POST':
        try:
            # Получаем ID продукта из скрытого поля или параметров
            p_id = request.POST.get('product_id')
            phone = request.POST.get('phone')
            price_raw = request.POST.get('total_price', '0')

            # Чистим цену: оставляем только цифры
            clean_price = "".join(re.findall(r'\d+', price_raw))

            # Собираем параметры
            h = request.POST.get('height', '-')
            l = request.POST.get('length', '-')
            w = request.POST.get('weight', '-')
            layers = request.POST.get('layers', '-')
            params_text = f"H:{h}, L:{l}, W:{w}, Сл:{layers}"

            if not phone:
                return JsonResponse({'success': False, 'error': 'Введите телефон'})

            # Создаем объект, но НЕ вызываем .save() сразу
            name = request.POST.get('name', '')
            order = Order.objects.create(
                product_id=request.POST.get('product_id'),
                name=name,
                phone_number=request.POST.get('phone'),
                parameters=request.POST.get('parameters', ''),
            )

            # Используем базовый метод сохранения, чтобы проскочить мимо
            # ошибок в BaseTimedModel или сигналах
            order.save()

            return JsonResponse({'success': True})

        except Exception as e:
            print(f"!!! ОШИБКА СЕРВЕРА: {e}")
            return JsonResponse({'success': False, 'error': str(e)})

    return JsonResponse({'success': False, 'error': 'Method not allowed'})
