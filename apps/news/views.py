from django.shortcuts import render, redirect
from apps.news.models import Post
from apps.main.forms import ContactFuterForm
from apps.main.models import NavbarFotoSlides


# Create your views here.

def show_news_page(request):
    posts = Post.objects.all()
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
        'posts': posts,
        'form': form,
        'home_slides': home_slides,
    }
    return render(request, 'news.html', context)


def show_post_detail_page(request, slug):
    post = Post.objects.get(slug=slug)
    form = ContactFuterForm()
    other_posts = Post.objects.exclude(pk=post.pk).order_by('-created_at')[:3]
    home_slides = NavbarFotoSlides.objects.all()[:3]

    if request.method == 'POST':
        form = ContactFuterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('main:home')
        else:
            form = ContactFuterForm()

    context = {
        'post': post,
        'form': form,
        'other_posts': other_posts,
        'home_slides': home_slides,
    }

    return render(request, 'post_detail.html', context)