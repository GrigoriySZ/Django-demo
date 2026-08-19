from django.shortcuts import render, redirect
from .models import Article
from .forms import ArticleForm

# request - обазательный параметр функции и идет всегда на первом месте
# def home(request):
#     # .objects.all - получает все объекты
#     articles = Article.objects.all()
#     # Каждый обработчик обязательно заканчивается return
#     return render(request=request, 
#                   template_name='demo/home.html', 
#                   context={'articles': articles})

# После отправки формы обязателен redirect для избежания повторной отправки

def home(request):
    if request.method == 'POST':
        form = ArticleForm(request.POST)
        if form.is_valid():
            form.save()
            # В redirect указываем имя URL
            return redirect('home')
    else: 
        form = ArticleForm() # Пустая форма для GET-запроса

    article = Article.objects.all().order_by('-id')
    return render(request=request,
                   template_name='demo/home.html',
                   context={'articles': article,
                        'form': form
                   })