from django.urls import path
from . import views

app_name = "account"
urlpatterns = [
    path('register', views.register_page, name= "register"),
    path('login', views.login_page, name= "login"),
    path('logout', views.user_logout, name= "logout"),
    path('edit', views.edit_profile, name= "edit"),
    path('contact', views.contactus, name='contact')
]
