from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Category, Tag, Post, Comment

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ("title", "author", "status", "created_at")
    list_filter = ("status", "category")
    search_fields = ("title", "body")

admin.site.register([Category, Tag, Comment])