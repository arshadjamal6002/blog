# blog/views.py

from django.shortcuts import render
from .models import Post # Import the Post model
from django.core.paginator import Paginator # Import Paginator

def home(request):
    # Query the database to get all Post objects, ordered by creation date (newest first)
    posts = Post.objects.all().order_by('-created_at')[:2]

    # Pass the posts to the template in a context dictionary
    context = {
        'posts': posts
    }

    # Render the index.html template with the context data
    return render(request, 'index.html', context)

# blog/views.py

from django.shortcuts import render, get_object_or_404 # Add get_object_or_404
from .models import Post

# In the home view in blog/views.py

# blog/views.py
from .models import Post, Category, Podcaster # Import DailyJournal


def home(request):
    latest_posts = Post.objects.all().order_by('-created_at')[:2]
    categories = Category.objects.all()
    trending_posts = Post.objects.filter(is_trending=True).order_by('-created_at')[:3]

    # Get all Podcaster objects
    podcasters = Podcaster.objects.all()

    context = {
        'posts': latest_posts,
        'categories': categories,
        'trending_posts': trending_posts,
        'podcasters': podcasters, # Pass podcasters to the template
    }
    return render(request, 'index.html', context)
# Add this new function
def post_detail(request, slug):
    # Fetch the specific post using the slug from the URL
    # If no post is found, it automatically returns a 404 "Page Not Found" error
    post = get_object_or_404(Post, slug=slug)

    context = {
        'post': post
    }

    return render(request, 'detail-page.html', context)



# ... your home and post_detail views ...
def post_list(request):
    all_posts = Post.objects.all().order_by('-created_at')

    # Set up the Paginator
    paginator = Paginator(all_posts, 4) # Show 4 posts per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj
    }
    return render(request, 'listing-page.html', context)

# blog/views.py

# ... existing imports and views ...

def about(request):
    return render(request, 'about.html')

def contact(request):
    return render(request, 'contact.html')