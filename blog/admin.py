from django.contrib import admin
from .models import Post, Comment

# Mendaftarkan model Post dan Comment ke Django Admin
admin.site.register(Post)
admin.site.register(Comment)