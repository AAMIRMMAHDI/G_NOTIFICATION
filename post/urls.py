from django.urls import path
from .views import post_detail, like_post, dislike_post 

urlpatterns = [
    path('<int:pk>/', post_detail, name='post_detail'),
    path('<int:pk>/like/', like_post, name='like_post'),
    path('<int:pk>/dislike/', dislike_post, name='dislike_post'),
]