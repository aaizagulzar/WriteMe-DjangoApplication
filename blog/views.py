from django.shortcuts import render,redirect,get_object_or_404
from .models import Post , Category
from .forms import BlogPostForm
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse


def home(request):
    posts = Post.objects.all().order_by('-created_at')  # Newest first
    categories = Category.objects.all() 
    return render(request, 'home.html', {'posts': posts, 'categories': categories})


def blog_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    return render(request, 'blog_detail.html', {'post': post})


def create_post(request):
    if request.method == 'POST':
        form = BlogPostForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('home')  # Go to home after submit
    else:
        form = BlogPostForm()
    return render(request, 'create.html', {'form': form})

def posts_by_category(request, category_id):
    category = Category.objects.get(id=category_id)
    posts = Post.objects.filter(category=category)
    categories = Category.objects.all()
    return render(request, 'home.html', {'posts': posts, 'categories': categories})

def contact_view(request):
    return render(request, 'contact.html')

def like_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    user = request.user

    if user in post.likes.all():
        post.likes.remove(user)
        liked = False
    else:
        post.likes.add(user)
        liked = True

    return JsonResponse({'liked': liked, 'likes_count': post.likes.count()})