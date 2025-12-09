from django.contrib import admin
from .models import Post


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):

    list_display = ("title", "slug", "author", "publish", "status")

    list_filter = ("created", "status", "publish", "author")

    prepopulated_fields = {"slug": ("title",)}

    date_hierarchy = "publish"

    ordering = ("status", "publish")
    
    search_fields = ("title", "body")
