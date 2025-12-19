from django.contrib import admin
from django.urls import path
from workshop.views import db_view  # Імпорт

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', db_view, name='home'), # Головна сторінка
]