# blog/admin.py

from django.contrib import admin
from .models import Post, Category

# Defines the admin options for the Category model
class CategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('name',)}

# Defines the admin options for the Post model
class PostAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('title',)}
    list_display = ('title', 'author', 'category', 'created_at')

# Register each model with its respective admin options
admin.site.register(Category, CategoryAdmin)
admin.site.register(Post, PostAdmin)