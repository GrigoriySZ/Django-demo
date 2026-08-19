# forms.Form - базовая форма без сохранения в БД
# forms.charField, forms.EmailField

# forms.ModelForm - форма с привязкой к конкретной модели

# Ключевые методы:
# request.methods == 'POST' - проверяет, отправил ли пользователь данные
# form.is_valid() - запускает встроенные или кастомные валидаторы
# form.cleaned_data - словарь с очищенными и приведенными у Py типам данными 
#   (доступен только после is_valid())
# form.save() - создает и сохраняет новый объект в БД

from django import forms
from .models import Article

class ArticleForm(forms.ModelForm):
    # Связь формы с определённой моделью
    class Meta:
        model = Article
        # Какие поля модели выводим в форму
        fields = ['title', 'content']
        # <input type="text">
        # Настройка кастомынх виджетов
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Введите заголовок'
            }),
            'content': forms.Textarea(attrs={
                'class': 'form-input',
                'placeholder': 'Текста статьи...',
                'rows': 4
            }),
        }