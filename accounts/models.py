from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    bio = models.TextField(max_length=200, null=True, blank=True)
    phone_number = models.CharField(max_length=12)
    email = models.EmailField()
    image = models.ImageField(default='default.jpg', upload_to="img/accounts", null=True, blank=True)

    def __str__(self):
        return self.user.username

class ContectUs(models.Model):
    name = models.CharField(max_length=50)
    email = models.EmailField()
    subject = models.CharField(max_length=100)
    body = models.TextField()

    def __str__(self):
        return f"{self.name} | {self.subject}"