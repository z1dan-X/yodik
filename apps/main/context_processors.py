from apps.shop.models import Category  # поменяй если путь другой

def categories(request):
    return {
        'categories': Category.objects.all()
    }