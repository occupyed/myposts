from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Post, Comment
from .forms import AddCommentForm

def post_list(request):
    all_posts = Post.objects.filter(published=True).order_by('-created_at')
    total_posts = all_posts.count()
    return render(request, 'post_list.html', {'posts': all_posts, 'total_posts': total_posts})

def post_detail(request, post_slug):
    post = get_object_or_404(Post, slug=post_slug)
    comments = Comment.objects.filter(post=post).order_by('-created_at')
    form = AddCommentForm()
    
    context = {
        'post': post,
        'comments': comments,
        'form': form,
    }
    
    return render(request, 'post_detail.html', context)

def add_comment(request, post_slug):
    post = get_object_or_404(Post, slug=post_slug)
    
    if request.method == 'POST':
        form = AddCommentForm(request.POST)
        if form.is_valid():
            Comment.objects.create(
                post=post,
                author=form.cleaned_data['name'],
                content=form.cleaned_data['comment']
            )
            messages.success(request, 'Your comment has been added successfully!')
            return redirect('post_detail', post_slug=post_slug)
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = AddCommentForm()
    
    comments = Comment.objects.filter(post=post).order_by('-created_at')
    context = {
        'post': post,
        'comments': comments,
        'form': form,
    }
    
    return render(request, 'post_detail.html', context)