from django.db import models
from django.contrib.auth.models import User
from django.utils.text import slugify
from django.urls import reverse
from django.utils.html import format_html

class Category(models.Model):
    title = models.CharField(max_length=50, verbose_name='نام دسته بندی')
    image = models.ImageField(upload_to='img/categories', verbose_name='عکس دسته بندی')
    slug = models.SlugField(null=True, blank=True, verbose_name='امضا')

    def save(self, *args, **kwargs):
        self.slug = slugify(self.title)
        return super().save()

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'دسته بندی'
        verbose_name_plural = 'دسته بندی ها'

class Article(models.Model):
    title = models.CharField(max_length=50, verbose_name='نام مقاله')
    description = models.TextField(verbose_name='توضیحات مقاله')
    author = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='نویسنده')
    image = models.ImageField(upload_to='img/articels', verbose_name='عکس مقاله')
    categories = models.ManyToManyField(Category, related_name='articles', verbose_name='دسته بندی ها')
    status = models.BooleanField(default=True, verbose_name='وضعیت')
    slug = models.SlugField(null=True, blank=True, verbose_name='امضا')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='زمان ساخت')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='زمان بروزرسانی')

    def save(self, *args, **kwargs):
        self.slug = slugify(self.title)
        return super().save()

    def get_absolute_url(self):
        return reverse('blogs:detail', kwargs={'slug':self.slug})

    def show_image(self):
        if self.image:
            return format_html("<img src='{}' width='30px' height='30px' />", self.image.url)
        else:
            return format_html('<h3 style="color:red">{}</h3>', 'تصویری وجود ندارد')

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'مقاله'
        verbose_name_plural = 'مقاله ها'

class Comment(models.Model):
    article = models.ForeignKey(Article, on_delete=models.CASCADE, related_name='comments', verbose_name='مقاله')
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='comments', verbose_name='نویسنده')
    parent = models.ForeignKey('self', on_delete=models.CASCADE, related_name='replies',null=True , blank=True, verbose_name='والد')
    body = models.TextField(verbose_name='نظر')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='زمان ثبت نظر')

    def __str__(self):
        return f'{self.author.username} | {self.article}'

    class Meta:
        verbose_name = 'نظر'
        verbose_name_plural = 'نظرات'

class Like(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='likes', verbose_name='کاربر')
    article = models.ForeignKey(Article, on_delete=models.CASCADE, related_name='likes', verbose_name='مقاله')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='زمان پسندیدن')

    def __str__(self):
        return f'{self.user.username} | {self.article}'

    class Meta:
        verbose_name = 'پسندیده'
        verbose_name_plural ='پسندیدها'