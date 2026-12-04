from django.urls import path
from .import views
urlpatterns = [
    path('register/', views.register_views, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('create_post/', views.create_post, name='create_post'),
    path('publish_post/',views.post_form,name='post_form'),
    path('post/<int:pk>', views.post_detail, name='post_details'),    
]