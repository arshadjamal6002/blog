# blog/models.py

from django.db import models

# Model for Tags (used by Podcasters)
class Tag(models.Model):
    name = models.CharField(max_length=50, unique=True)
    slug = models.SlugField(max_length=50, unique=True)

    def __str__(self):
        return self.name

# Model for the Podcaster cards on the homepage
class Podcaster(models.Model):
    name = models.CharField(max_length=100)
    profile_picture = models.ImageField(upload_to='podcasters/')
    is_verified = models.BooleanField(default=True)
    tags = models.ManyToManyField(Tag, blank=True)

    # Social Media Links (optional)
    twitter_url = models.URLField(max_length=200, null=True, blank=True)
    facebook_url = models.URLField(max_length=200, null=True, blank=True)
    pinterest_url = models.URLField(max_length=200, null=True, blank=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name
    
# blog/models.py

class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100, unique=True)
    # We'll make the image optional
    category_image = models.ImageField(upload_to='category_images/', null=True, blank=True)
        # Add this relationship

    class Meta:
        # This corrects the plural name in the admin panel
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.name
    
class Post(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True)
    author = models.CharField(max_length=100)

    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)

    content = models.TextField()

    # Add this new field for the image
    main_image = models.ImageField(upload_to='post_images/', null=True, blank=True)
        # Add these two new fields
    episode_number = models.IntegerField(null=True, blank=True)
    duration = models.CharField(max_length=50, null=True, blank=True)
    is_trending = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title