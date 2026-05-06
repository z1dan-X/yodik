from django.shortcuts import render, redirect
from .models import BlogVideo
from apps.main.forms import ContactFuterForm
from apps.main.models import NavbarFotoSlides

# Create your views here.


def show_blog_page(request):
    videos = BlogVideo.objects.all()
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
        'videos': videos,
        'form': form,
        'home_slides': home_slides,
    }
    return render(request, 'blog.html', context)