
from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone



class PublishedManger(models.Manager):

    def get_queryset(self):
        
        return super().get_queryset().filter(status='published')

class Post(models.Model):

    STATUS_CHOICES = (('draft',"Draft"),('published','Published'))

    title = models.CharField(max_length=250)
    slug=models.CharField(max_length=300, unique_for_date='publish')
    body = models.TextField()
    status= models.CharField(max_length=50, choices=STATUS_CHOICES, default='draft')
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='blog_posts')
    publish= models.DateTimeField(default=timezone.now)

    objects = models.Manager()
    published = PublishedManger()

    class Meta:

        ordering = ['-publish']

    
    def __str__(self):

        return self.title