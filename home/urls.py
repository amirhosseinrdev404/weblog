from django.urls import path
from . import views

app_name = 'home'
urlpatterns = [
    path('', views.HomeView.as_view(), name='main'),
    path('sidebar', views.Sidebar.as_view(), name='sidebar')
]