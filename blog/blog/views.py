from django.shortcuts import render
from django.http import HttpResponse
from .models import Post, Category

# Create your views here.
#def index(request):
    #return HttpResponse("<h1>Hello my name is tshering</h1>")

def index(request):
    posts = Post.objects.all()
    categories = Category.objects.all()
    return render(request, 'blog/home.html', {'posts': posts, 'categories': categories})

def post_detail(request, slug): 
    post = Post.objects.get(slug=slug)
    return render(request, 'blog/post_detail.html', {'post': post})

def about(request):
    return HttpResponse("<h1>I study at texas</h1>")