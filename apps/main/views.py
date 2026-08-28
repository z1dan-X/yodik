from django.http import HttpResponse
from django.shortcuts import render, redirect
from .forms import ContactForm, ContactFuterForm
from .models import Workers, Comments, ActivitySection, ActivityStat, TelegramLink, NavbarFotoSlides, OurPartners, ContactsPagePhoto
from apps.shop.models import Product

# Create your views here.


def show_home_page(request):
    products = Product.objects.all()[:6]
    partners = OurPartners.objects.all()
    comments = Comments.objects.all()[:3]
    telegram_link = TelegramLink.objects.first()
    form = ContactFuterForm()
    home_slides = NavbarFotoSlides.objects.all()[:3]


    if request.method == 'POST':
        form = ContactFuterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('main:home')
        else:
            form = ContactFuterForm()

    context = {
        'products': products,
        'comments': comments,
        'form': form,
        'telegram_link': telegram_link,
        'home_slides': home_slides,
        'partners': partners
    }
    return render(request, 'index.html', context)


def show_about_us_page(request):
    comments = Comments.objects.all()[:3]
    workers = Workers.objects.all()
    activity = ActivitySection.objects.first()
    stats = ActivityStat.objects.all()
    form = ContactFuterForm()
    home_slides = NavbarFotoSlides.objects.all()[:3]

    if request.method == 'POST':
        form = ContactFuterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('main:home')
        else:
            form = ContactFuterForm()

    context = {
        'comments': comments,
        'form': form,
        'workers': workers,
        'activity': activity,
        'stats': stats,
        'home_slides': home_slides,
    }
    return render(request, 'about_us.html', context)


def show_services_page(request):
    form = ContactFuterForm()
    home_slides = NavbarFotoSlides.objects.all()[:3]

    if request.method == 'POST':
        form = ContactFuterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('main:home')
        else:
            form = ContactFuterForm()

    context = {
        'form': form,
        'home_slides': home_slides,
    }
    return render(request, 'services.html', context)



def show_success_page(request):
    return render(request, 'success_page.html')


def show_contacts_page(request):
    contacts_photo = ContactsPagePhoto.objects.last()

    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('main:home')

    else:
        form = ContactForm()

    context = {
        'contacts_photo': contacts_photo,
        'form':form
    }

    return render(request, 'contacts.html', context)


def custom_404(request, _):
    return HttpResponse('<h1>404</h1>', status=404)