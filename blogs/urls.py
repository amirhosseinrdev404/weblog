from django.urls import path
from . import views

app_name = "blog"
urlpatterns = [
    path('list', views.article_list, name="list"),
    path('detail/<slug:slug>', views.article_detail, name="detail"),
    path('category/<slug:slug>', views.category, name="category"),
    path('search', views.search_article, name="search_article"),
    path('like/<slug:slug>/<int:pk>', views.like, name="like")
]
