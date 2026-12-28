from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic.list import ListView
from django.views.generic.detail import DetailView
from django.views.generic import View
from .models import Article, Category, Comment, Like
from django.core.paginator import Paginator
from django.http import JsonResponse

# class ArticleListView(ListView):
#     template_name = 'blogs/article_list.html'
#     model = Article
#     paginate_by = 1

class ArticleListView(View):
    def get(self, request):
        articles = Article.objects.all()
        paginator = Paginator(articles, 1)
        page_number = request.GET.get('page')
        article_list = paginator.get_page(page_number)
        return render(request, 'blogs/article_list.html' , {'articles':article_list})

# class ArticleDetailView(DetailView):
#     model = Article

class ArticleDetailView(View):
    def get(self, request, slug):
        article = get_object_or_404(Article, slug=slug)
        if not request.user.is_authenticated:
            return redirect('accounts:login')
        if request.user.likes.filter(article__slug=article.slug, user_id=request.user.id).exists():
            is_liked = True
        else:
            is_liked = False
        return render(request, 'blogs/article_detail.html', {'article':article, 'is_liked':is_liked})

    def post(self, request, slug):
        article = get_object_or_404(Article, slug=slug)
        parent_id = request.POST.get('parent_id')
        message = request.POST.get('message')
        Comment.objects.create(article=article, auther=request.user, body=message, parent_id=parent_id)
        return render(request, 'blogs/article_detail.html', {'article':article})

class CategoryListView(View):
    def get(self, request):
        categories = Category.objects.all()
        paginator = Paginator(categories, 1)
        page_number = request.GET.get('page')
        category_list = paginator.get_page(page_number)
        return render(request, 'blogs/category_list.html', {'categories':category_list})

class CategoryDetailView(View):
    def get(self, request, slug):
        category = get_object_or_404(Category, slug=slug)
        articles = category.articles.all()
        paginator = Paginator(articles, 1)
        page_number = request.GET.get('page')
        article_list = paginator.get_page(page_number)
        return render(request, 'blogs/article_list.html', {'articles':article_list})

class SearchArticleView(View):
    def get(selg, request):
        q = request.GET.get('q')
        articles = Article.objects.filter(title__icontains=q)
        paginator = Paginator(articles, 1)
        page_number = request.GET.get('page')
        article_list = paginator.get_page(page_number)
        return render(request, 'blogs/article_list.html', {'articles':article_list})
    
class LikeView(View):
    def get(self, request, slug, pk):
        try:
            like = Like.objects.get(article__slug = slug, user_id = request.user.id)
            like.delete()
            return JsonResponse({'response':'unliked'})
        except:
            Like.objects.create(article_id=pk, user_id=request.user.id)
            return JsonResponse({'response':'liked'})
        