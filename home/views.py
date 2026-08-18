from django.shortcuts import render
from django.http import HttpResponse
from django.views.generic.base import TemplateView
from django.views.generic.list import ListView
from blogs.models import Article

class HomePageView(ListView):
    template_name = 'home/index.html'
    model = Article

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['name'] = 'Amirhossein'
        return context

class Sidebar(TemplateView):
    template_name = 'sidebar.html'