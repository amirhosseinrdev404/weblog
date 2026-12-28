from django.urls import path
from . import views
from django.contrib import admin

admin.site.site_header = 'مقاله ها'

app_name = 'blogs'
urlpatterns = [
    path('list', views.ArticleListView.as_view(), name='list'),
    path('detail/<slug:slug>', views.ArticleDetailView.as_view(), name='detail'),
    path('category/list', views.CategoryListView.as_view(), name='category_list'),
    path('category/detail/<slug:slug>', views.CategoryDetailView.as_view(), name='category_detail'),
    path('search', views.SearchArticleView.as_view(), name='search_article'),
    path('like/<slug:slug>/<int:pk>', views.LikeView.as_view(), name='like'),
]