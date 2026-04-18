from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
     path('create/', views.create_post, name='create_post'),
     path('post/<int:post_id>/like/', views.like_post, name='like_post'),
    path('post/<int:pk>/', views.blog_detail, name='blog_detail'),
     path('category/<int:category_id>/', views.posts_by_category, name='posts_by_category'),
     path('contact/', views.contact_view, name='contact'),

]
