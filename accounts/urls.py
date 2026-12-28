from django.urls import path
from . import views

app_name = 'accounts'
urlpatterns = [
    path('register', views.RegisterView.as_view(), name='register'),
    path('login', views.LoginView.as_view(), name='login'),
    path('logout', views.LogoutView.as_view(), name='logout'),
    path('edit', views.UserEditView.as_view(), name='user_edit'),
    path('contactus', views.ContactUsView.as_view(), name='contact_us'),
]