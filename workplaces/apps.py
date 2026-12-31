"""Конфигурация приложения «рабочие места»."""

from django.apps import AppConfig


class WorkplacesConfig(AppConfig):
    """Настройки приложения «рабочие места»."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "workplaces"
