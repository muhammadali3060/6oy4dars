from django.shortcuts import render, get_object_or_404
from .models import Category, News

def home(request):
    categories = Category.objects.all()
    news = News.objects.all().order_by('-created_at')

    return render(request, 'home.html', {
        'categories': categories,
        'news': news
    })


def news_detail(request, id):
    news_item = get_object_or_404(News, id=id)
    news_item.views += 1
    news_item.save()

    return render(request, 'detail.html', {
        'news': news_item
    })