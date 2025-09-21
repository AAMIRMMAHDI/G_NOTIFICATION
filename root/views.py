from django.shortcuts import render
from django.core.paginator import Paginator
from post.models import Post

def index(request):
    # پست‌های اصلی برای بخش "آخرین اخبار"
    posts = Post.objects.all().order_by('-created_at')
    paginator = Paginator(posts, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    # پست‌های پربازدید برای بخش "پربازدیدترین مطالب"
    popular_posts = Post.objects.order_by('-views')[:4]  # 4 پست پربازدید (3 + 1 برای "مشاهده همه")
    
    context = {
        'page_obj': page_obj,
        'popular_posts': popular_posts,
    }
    return render(request, "root/index.html", context)