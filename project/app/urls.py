from django.urls import path
from . import views

urlpatterns = [
    path('', views.blog_list, name ='blog_list'),
    path('create/', views.create_blog, name ='create_blog'),
    path('<int:blog_id>/edit/', views.blog_edit, name ='blog_edit'),
    path('<int:blog_id>/delete/', views.blog_delete, name ='blog_delete'),
    path('register/', views.register, name ='register'),
    path('blogs/<int:blog_id>/', views.blog_detail, name='blog_detail'),
     path('search/', views.blog_search, name='blog_search'),
    
] 
 