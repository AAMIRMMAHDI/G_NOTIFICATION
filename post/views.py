from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from .models import Post, Comment, Profile, Like
from .forms import CommentForm

def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    post.increment_views()
    popular_posts = Post.objects.order_by('-views')[:3]
    comments = Comment.objects.filter(post=post, parent=None)

    if request.method == 'POST' and request.user.is_authenticated:
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.user = request.user
            parent_id = request.POST.get('parent_id')
            if parent_id:
                comment.parent = get_object_or_404(Comment, pk=parent_id)
            comment.save()
            return redirect('post_detail', pk=pk)
    else:
        form = CommentForm()

    likes_count = post.likes.filter(is_like=True).count()
    dislikes_count = post.likes.filter(is_like=False).count()
    user_liked = post.likes.filter(user=request.user, is_like=True).exists() if request.user.is_authenticated else False
    user_disliked = post.likes.filter(user=request.user, is_like=False).exists() if request.user.is_authenticated else False

    context = {
        'post': post,
        'popular_posts': popular_posts,
        'comments': comments,
        'form': form,
        'likes_count': likes_count,
        'dislikes_count': dislikes_count,
        'user_liked': user_liked,
        'user_disliked': user_disliked,
    }
    return render(request, 'post/post_detail.html', context)

@login_required
def like_post(request, pk):
    post = get_object_or_404(Post, pk=pk)
    like, created = Like.objects.get_or_create(post=post, user=request.user, defaults={'is_like': True})
    
    if not created:
        if like.is_like:
            like.delete()
        else:
            like.is_like = True
            like.save()

    return JsonResponse({
        'likes_count': post.likes.filter(is_like=True).count(),
        'dislikes_count': post.likes.filter(is_like=False).count(),
        'user_liked': post.likes.filter(user=request.user, is_like=True).exists(),
        'user_disliked': post.likes.filter(user=request.user, is_like=False).exists(),
    })

@login_required
def dislike_post(request, pk):
    post = get_object_or_404(Post, pk=pk)
    like, created = Like.objects.get_or_create(post=post, user=request.user, defaults={'is_like': False})
    
    if not created:
        if not like.is_like:
            like.delete()
        else:
            like.is_like = False
            like.save()

    return JsonResponse({
        'likes_count': post.likes.filter(is_like=True).count(),
        'dislikes_count': post.likes.filter(is_like=False).count(),
        'user_liked': post.likes.filter(user=request.user, is_like=True).exists(),
        'user_disliked': post.likes.filter(user=request.user, is_like=False).exists(),
    })


