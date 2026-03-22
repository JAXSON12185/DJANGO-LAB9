from django.urls import path
from . import views

urlpatterns = [
    path('', views.index),            
    path('about/', views.about),       
    path('projects/<int:project_id>/', views.projects), 
    path('info/', views.info),         
]