# blog/admin.py

from django.contrib import admin
from .models import Post, Category, Podcaster, Tag

# ... your existing CategoryAdmin and PostAdmin classes ...

# class DailyJournalAdmin(admin.ModelAdmin):
#     list_display = ('day_number', 'date', 'emotion')

# # Register the new model
# admin.site.register(DailyJournal, DailyJournalAdmin)

# ... your existing CategoryAdmin and PostAdmin classes ...

# class TagAdmin(admin.ModelAdmin):
#     prepopulated_fields = {'slug': ('name',)}

# class ProjectCardAdmin(admin.ModelAdmin):
#     list_display = ('title', 'show_verified_badge')


# Defines the admin options for the Category model
class CategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('name',)}

# Defines the admin options for the Post model
class PostAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('title',)}
    list_display = ('title', 'author', 'category', 'created_at')

# Custom admin for Tag
class TagAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('name',)}

# Custom admin for Podcaster
class PodcasterAdmin(admin.ModelAdmin):
    list_display = ('name', 'is_verified')

# Register all models with their custom admin options
admin.site.register(Category, CategoryAdmin)
admin.site.register(Post, PostAdmin)
admin.site.register(Tag, TagAdmin)
admin.site.register(Podcaster, PodcasterAdmin)
# # Register the new models
# admin.site.register(Tag, TagAdmin)
# admin.site.register(ProjectCard, ProjectCardAdmin)
