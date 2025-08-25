from django.urls import path
from userauth import views

urlpatterns = [
    path('', views.home, name='home'),
    path('signup/', views.signup, name='signup'),
    path('loginn/', views.loginn, name='loginn'),
    path('logout/', views.logout_view, name='logout'),
    path('upload/', views.upload, name='upload'),
    path('like-post/<str:id>/', views.likes, name='like-post'),
    path('post/<str:id>/', views.home_posts, name='home-posts'),
    path('explore/', views.explore, name='explore'),
    path('profile/<str:username>/', views.profile, name='profile'),
    path('follow/',views.follow),
    path('delete/<str:id>/', views.delete, name='delete-follow'),
    path('search-results/', views.search_results, name='search-results')
]
