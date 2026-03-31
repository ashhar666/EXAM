from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),

    path('home/', views.users_home, name='users_home'),

    path('register/', views.user_register, name='user_register'),
    path('login/', views.login_page, name='login_page'),
    path('logout/', views.logout_view, name='logout_view'),

    path('blogs/', views.blog_list, name='blog_list'),
    path('blog/<int:pk>/', views.blog_detail, name='blog_detail'),
    path('blog/add/', views.blog_add, name='blog_add'),
    path('blog/<int:pk>/edit/', views.blog_edit, name='blog_edit'),
    path('blog/<int:pk>/delete/', views.blog_delete, name='blog_delete'),

    path('dashboard/', views.dashboard, name='dashboard'),

]
