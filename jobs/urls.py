from django.urls import path
from . import views 
from .views import logout_view

urlpatterns = [
    path('login/', views.login_view, name='login'), 
    path('profile/', views.profile, name='profile'),
    path('register/', views.register, name='register'),
    path('logout/', logout_view, name='logout'),
    path('home/', views.home, name='home'),
    path('', views.job_list, name='home'),  # Home page URL points to job_list view
    path('bookmark/<int:job_id>/', views.bookmark_job, name='bookmark_job'),
    path('bookmarked/', views.bookmarked_jobs, name='bookmarked_jobs'),
    path('job/<int:job_id>/', views.job_detail, name='job_detail'),
]
