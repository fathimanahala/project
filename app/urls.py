from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.index, name='index'),
    path('photography/', views.photography, name='photography'),
    path('travel/', views.travel, name='travel'),
    path('fashion/', views.fashion, name='fashion'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('create/',views.create,name='create'),
    path('login/',views.login_user,name='login_user'),
    path('logout/',views.log_out,name='log_out'),
    path('change_password/',views.change_password,name='change_password'),
    path('signup/',views.signup,name='signup'),
    path('edit_blog/<int:id>/',views.edit_blog,name='edit_blog'),
    path('delete_blog/<int:id>/',views.delete_blog,name='delete_blog'),
    path('like/<int:blog_id>/', views.like_blog, name='like_blog'),
    path('dislike/<int:blog_id>/', views.dislike_blog, name='dislike_blog'),




    path('password-reset/', 
         auth_views.PasswordResetView.as_view(template_name='password_reset_form.html'), 
         name='password_reset'),

    path('password-reset/done/', 
         auth_views.PasswordResetDoneView.as_view(template_name='password_reset_done.html'), 
         name='password_reset_done'),

    path('reset/<uidb64>/<token>/', 
         auth_views.PasswordResetConfirmView.as_view(template_name='password_reset_confirm.html'), 
         name='password_reset_confirm'),

    path('reset/done/', 
         auth_views.PasswordResetCompleteView.as_view(template_name='password_reset_complete.html'), 
         name='password_reset_complete'),
]
