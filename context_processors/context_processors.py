from blogs.models import Article, Category

def recent_article(request):
    recent_article = Article.objects.order_by("-created_at")[:3]
    categories = Category.objects.all()
    return {'recent_article': recent_article, 'categories': categories}