from django.urls import path
from . import views 




urlpatterns = [
    path('', views.index, name='index'),
    path('login/<str:username>/', views.contact_view, name='login'),
    path('projects/', views.main_page, name='projects'),
    path('creation/<str:username>/', views.create_project, name='creation'),
    path('your_projects/', views.your_projects, name='your_projects'),
]