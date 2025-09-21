from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse

class Category(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    def __str__(self): return self.name
    def get_absolute_url(self): return reverse('category_list')

class Post(models.Model):
    title = models.CharField(max_length=200)
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    content = models.TextField()
    image = models.ImageField(upload_to='posts/', blank=True, null=True)
    categories = models.ManyToManyField(Category)
    created_at = models.DateTimeField(auto_now_add=True)
    views = models.PositiveIntegerField(default=0)
    share_enabled = models.BooleanField(default=True)

    def __str__(self): return self.title
    def get_absolute_url(self): return reverse('post_detail', args=[self.pk])
    def increment_views(self):
        self.views += 1
        self.save()