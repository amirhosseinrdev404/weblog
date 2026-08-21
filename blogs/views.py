from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic.list import ListView
from django.views.generic.detail import DetailView
from .models import Article, Category, Comment, Like
from django.utils import timezone
from django.core.paginator import Paginator
from django.http import JsonResponse

# class ArticleListView(ListView):
#     model = Article
#     paginate_by = 1

def article_list(request):
    articles = Article.objects.all()
    paginator = Paginator(articles, 1)
    page_number = request.GET.get('page')
    article_list = paginator.get_page(page_number)
    return render(request, 'blogs/article_list.html', {'articles': article_list})

# class ArticleDetailView(DetailView):
#     model = Article

def article_detail(request, slug):
    article = get_object_or_404(Article, slug=slug)
    if request.method == 'POST':
        parent_id = request.POST.get('parent_id')
        message = request.POST.get('message')
        Comment.objects.create(article=article, author=request.user, body=message, parent_id=parent_id)
    if request.user.likes.filter(article__slug=article.slug, user_id=request.user.id).exists():
        is_liked = True
    else:
        is_liked = False
    return render(request, "blogs/article_detail.html", {'article': article, 'is_liked': is_liked})


def category(request, slug):
    categories = get_object_or_404(Category, slug=slug)
    articles = categories.articles.all()
    paginator = Paginator(articles, 1)
    page_number = request.GET.get('page')
    list_page = paginator.get_page(page_number)
    return render(request, "blogs/article_list.html", {'articles': list_page})

def search_article(request):
    q = request.GET.get('q')
    articles = Article.objects.filter(title__icontains=q)
    paginator = Paginator(articles, 1)
    page_number = request.GET.get('page')
    article_list = paginator.get_page(page_number)
    return render(request, 'blogs/article_list.html', {'articles': article_list})

def like(request, slug, pk):
    try:
        like = Like.objects.get(article__slug=slug, user_id=request.user.id)
        like.delete()
        return JsonResponse({'response':"unliked"})
    except:
        Like.objects.create(article_id=pk, user_id=request.user.id)
        return JsonResponse({'response':"liked"})