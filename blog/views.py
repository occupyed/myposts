from django.shortcuts import render
from .models import Post, Comment

# Create your views here.

def index(request):
    all_posts = Post.objects.filter(published=True).order_by('-created_at')
    total_posts = all_posts.count()
    return render(request, 'index.html', {'posts': all_posts, 'total_posts': total_posts})

def post_detail(request, post_id=None, post_slug=None):
    try:
        post = Post.objects.get(id=post_id, slug=post_slug)
    except Post.DoesNotExist:
        return render(request, '404.html', status=404)
    return render(request, 'post_detail.html', {'post': post}, status=200)

def home(request):
    return render(request, 'home.html')

def template_demo(request):
    context = {
        'user': 'Dummy User',
        'current_time': '2024-06-01 12:00:00',
        'posts': [
            {'title': 'First Post', 'content': 'This is the first post.', 'tags': ['django', 'python']},
            {'title': 'Second Post', 'content': 'This is the second post.', 'tags': ['web', 'tutorial']}
        ],
        'is_admin': False,
        'numbers': [1, 2, 3, 4, 5],
        'message': 'Welcome to the demo!',
        'price': 1234.567,
        'date': '2025-09-03',
        'empty_list': [],
        'html_snippet': '<strong>Safe HTML</strong>',
    }
    return render(request, 'demo.html', context)
