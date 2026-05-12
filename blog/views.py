from django.shortcuts import render, get_object_or_404
from .models import Post, Category, Comment
from django.contrib.auth.models import User

def main_view(request):
    num_posts = Post.objects.all().count()
    return render(request, 'main.html', {'num_posts': num_posts})

def users_view(request):
    users = User.objects.all().values()
    return render(request, 'users.html', {'users': users})

def blogs_view(request):
    posts = Post.objects.all()
    return render(request, 'blogs.html', {'posts': posts})


def blog_details(request, id):

    post = get_object_or_404(Post, id=id)


    comments = Comment.objects.filter(post_id=id)


    return render(request, 'blogdetails.html', {
        'post': post,
        'comments': comments
    })

def categories_view(request):
    categories = Category.objects.all()
    return render(request, 'categories.html', {'categories': categories})

def comments_view(request):
    comments = Comment.objects.all()
    return render(request, 'comments.html', {'comments': comments})