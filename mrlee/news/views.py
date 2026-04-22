from django.shortcuts import render, redirect
from .models import Artiles
from .forms import ArticlesFrorm
# Create your views here.
def news_home(request):
    news = Artiles.objects.order_by('-data')
    return render(request,'news/news_home.html',{'news':news})
def create(request):
    error = ''
    if request.method == 'POST':
        form = ArticlesFrorm(request.POST)
        if form.is_valid():
            form.save()
        else:
            error = 'Форма была неверной'

    form = ArticlesFrorm
    data = {
        'form': form,
        'error': error
    }
    return render(request,'news/create.html',data)