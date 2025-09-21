from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('post.urls')),
    path('', include('root.urls')),
    path('category/', include('category.urls')),
    path('account/', include('account.urls')),  # این خط مهمه – URLهای allauth رو اضافه می‌کنه
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)