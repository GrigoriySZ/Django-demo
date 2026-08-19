from django.urls import path
from .views import home

# Список путей к эндпоинтам в приложении
# home -> http://localhost:8000/
urlpatterns = [
    path('', home, name='home'),
]