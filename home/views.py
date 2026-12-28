from django.shortcuts import render
from django.views.generic.list import ListView
from django.views.generic.base import TemplateView
from blogs.models import Article

class HomeView(ListView):
    template_name = 'home/index.html'
    model = Article

class Sidebar(TemplateView):
    template_name = 'sidebar.html'
    