from django.contrib import admin
from .models import Article, Category, Comment, Like

class FilterByTitle(admin.SimpleListFilter):
    title = 'کلید ها'
    parameter_name = 'title'

    def lookups(self, request, model_admin):
        return (
            ('3', 'سه'),
            ('2', 'دو'),
            ('1', 'یک')
        )
    def queryset(self, request, queryset):
        if self.value():
            return queryset.filter(title__icontains=self.value())

@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ['__str__', 'title', 'author', 'status', 'show_image']
    list_editable = ['title', 'author', 'status']
    list_filter = ['status', FilterByTitle]
    search_fields = ['title']

admin.site.register(Category)
admin.site.register(Like)
admin.site.register(Comment)