from django.urls import path
from . import views

urlpatterns = [
    path('Welcome/', views.get_api, name='get_api'),
    path('sonali/', views.get_apis, name='get_api'),
    path('about/', views.introduction, name='new_api'),
    path('post/', views.post_api, name='post_api'),
]
