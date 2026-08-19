from django.db import models

class Article(models.Model):
    title = models.CharField(max_length=200, verbose_name='Заголовок')
    content = models.TextField(verbose_name='Текст')

    # Строковое представление объекта в админке
    def __str__(self):
        return self.title
    