from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Post, Comment
from .forms import AddCommentForm

def post_list(request):
    all_posts = Post.objects.filter(published=True).order_by('-created_at')
    total_posts = all_posts.count()
    return render(request, 'post_list.html', {'posts': all_posts, 'total_posts': total_posts})

def post_detail(request, post_slug):
    try:
        post = Post.objects.get(slug=post_slug)
    except Post.DoesNotExist:
        return render(request, '404.html')
    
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
    print(request.POST)
    
    if request.method == 'POST':
        form = AddCommentForm(data=request.POST)
        print(dir(form))
        if form.is_valid():
            cleaned_data = form.cleaned_data
            Comment.objects.create(
                post=post,
                author=cleaned_data['author'],
                content=cleaned_data['content']
            )
            return redirect('post_detail', post_slug=post_slug)
        else:
            print(form.errors)
    else:
        form = AddCommentForm()
    
    # comments = Comment.objects.filter(post=post).order_by('-created_at')
    # context = {
    #     'post': post,
    #     'comments': comments,
    #     'form': form,
    # }
    
    # return render(request, 'post_detail.html', context)