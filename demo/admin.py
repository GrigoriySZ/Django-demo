from django.contrib import admin
from .models import Article

# admin.site.register(Article)

@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    # Какие колонки показывать в списке
    list_display = ('id', 'title')
    # По каким полям искать
    search_fields = ('title', 'content')