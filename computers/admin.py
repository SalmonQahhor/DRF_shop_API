from django.contrib import admin

from .models import Category, Comment, Computer

admin.site.register(Category)
admin.site.register(Comment)
admin.site.register(Computer)
