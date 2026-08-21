from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, verbose_name="کاربر")
    bio = models.TextField(max_length=200, null=True, blank=True, verbose_name="توضیحات")
    phone_number = models.CharField(max_length=12, verbose_name="شماره تلفن")
    email = models.EmailField(verbose_name="ایمیل")
    image = models.ImageField(default='default.jpg', upload_to="img/accounts", null=True, blank=True, verbose_name="عکس")

    def __str__(self):
        return self.user.username
    
    class Meta:
        verbose_name = "پروفایل"
        verbose_name_plural = "پروفایل ها"

class ContectUs(models.Model):
    name = models.CharField(max_length=50, verbose_name="نام")
    email = models.EmailField(verbose_name="ایمیل")
    subject = models.CharField(max_length=100, verbose_name="موضوع")
    body = models.TextField(verbose_name="پیام")

    def __str__(self):
        return f"{self.name} | {self.subject}"
    
    class Meta:
        verbose_name = "ارتباط با ما"
        verbose_name_plural = "ارتباط با ما"