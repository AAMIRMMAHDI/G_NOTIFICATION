from django.shortcuts import render
from django.core.paginator import Paginator
from .models import Category, Post
from django.contrib.auth.models import User

def category_list(request):
    categories = Category.objects.all()
    posts = Post.objects.all().order_by('-created_at')  # همه پست‌ها
    paginator = Paginator(posts, 6)  # 6 پست در هر صفحه (2 ستونی، 3 ردیف)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    popular_posts = Post.objects.order_by('-views')[:4]  # 4 پست پربازدید
    post_count = Post.objects.count()  # تعداد کل پست‌ها
    author_count = User.objects.filter(post__isnull=False).distinct().count()  # نویسندگان فعال

    context = {
        'categories': categories,
        'page_obj': page_obj,
        'popular_posts': popular_posts,
        'post_count': post_count,
        'author_count': author_count,
    }
    return render(request, 'category/category_list.html', context)

def category_detail(request, pk):
    category = Category.objects.get(pk=pk)
    posts = Post.objects.filter(categories=category).order_by('-created_at')
    paginator = Paginator(posts, 6)  # 6 پست در هر صفحه
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    categories = Category.objects.all()
    popular_posts = Post.objects.order_by('-views')[:4]  # 4 پست پربازدید
    post_count = posts.count()  # تعداد پست‌های این دسته‌بندی
    author_count = User.objects.filter(post__categories=category).distinct().count()  # نویسندگان این دسته‌بندی

    context = {
        'category': category,
        'categories': categories,
        'page_obj': page_obj,
        'popular_posts': popular_posts,
        'post_count': post_count,
        'author_count': author_count,
    }
    return render(request, 'category/category_list.html', context)