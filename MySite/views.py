from django.shortcuts import render
from django.http import HttpResponse
from main.models import Post

def home_page(request):
    posts = Post.objects.all().order_by('-created_at')[:5]

    context = {
        'posts': posts,
        'title': 'Trang chu MySite',
        'description': 'Chao mung den voi website Django cua ban!',
        'total_posts': Post.objects.count()
    }
    return render(request, 'main/home.html', context)

def about_page(request):
    context = {
        'title': 'Gioi thieu',
        'description': 'Website duoc xay dung bang Django'
    }
    return render(request, 'main/about.html', context)
