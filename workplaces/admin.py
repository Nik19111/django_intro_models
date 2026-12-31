"""Панель администрирования приложения «рабочие места»."""

from django.contrib import admin

from .models import Workplace


@admin.register(Workplace)
class WorkplaceAdmin(admin.ModelAdmin):
    """Панель управления рабочими местами."""

    list_display = ("table_number", "employee")
    search_fields = ("table_number",)
