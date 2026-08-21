from django.contrib import admin
from .models import Category, Article, Comment, Like

class FilterByTitle(admin.SimpleListFilter):
    title = "کلید های پر تکرار"
    parameter_name = 'title'

    def lookups(self, request, model_admin):
        return (
            ("python", 'پایتون'),
            ('p', 'پی')
        )

    def queryset(self, request, queryset):
        if self.value():
            return queryset.filter(title__icontains=self.value())

@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ['__str__', 'title', 'author', 'status', 'show_image']
    list_editable = ['title', 'author', 'status']
    list_filter = ['status', FilterByTitle]
    search_fields = ['title', 'description']
    # fields = ['description', 'title']

admin.site.register(Category)
admin.site.register(Comment)
admin.site.register(Like)

admin.site.header = "وبلاگ ها"