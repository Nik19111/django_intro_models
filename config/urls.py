"""Система маршрутизации проекта."""

from django.contrib import admin
from django.http import HttpResponse
from django.urls import path


def home(request):
    """Стартовая страница проекта."""
    return HttpResponse(
        "Проект Django запущен: приложения «сотрудники» и «рабочие места»."
    )


urlpatterns = [
    path("admin/", admin.site.urls),
    path("", home),
]
