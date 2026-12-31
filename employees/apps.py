"""Конфигурация приложения «сотрудники»."""

from django.apps import AppConfig


class EmployeesConfig(AppConfig):
    """Настройки приложения «сотрудники»."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "employees"
