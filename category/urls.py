from django.urls import path
from .views import category_list, category_detail

urlpatterns = [
    path('', category_list, name='category_list'),  # همه پست‌ها
    path('<int:pk>/', category_detail, name='category_detail'),  # پست‌های یه دسته‌بندی
]