from django.contrib import admin
from .models import Category, Post, Comment

# Register your models here.
admin.site.site_header = "Blog CMS Administration"
admin.site.site_title = "Blog Admin Portal"
admin.site.index_title = "Welcome to the Blog Admin Portal"
admin.site.register(Post)
admin.site.register(Category)
admin.site.register(Comment)

