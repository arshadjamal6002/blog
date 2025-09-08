# blog/urls.py

from django.urls import path
from . import views

# blog/urls.py

urlpatterns = [
    path('', views.home, name='home'),
    path('post/<slug:slug>/', views.post_detail, name='post_detail'),
    # Add this new path for the listing page
    path('posts/', views.post_list, name='post_list'),
        # Add these two new paths
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
]