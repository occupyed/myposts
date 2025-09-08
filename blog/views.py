from django.shortcuts import render
from .models import Post, Comment

def post_list(request):
    all_posts = Post.objects.filter(published=True).order_by('-created_at')
    total_posts = all_posts.count()
    return render(request, 'post_list.html', {'posts': all_posts, 'total_posts': total_posts})

def post_detail(request, post_slug=None):
    try:
        post = Post.objects.get(slug=post_slug)
    except Post.DoesNotExist:
        return render(request, '404.html', status=404)
    return render(request, 'post_detail.html', {'post': post}, status=200)
