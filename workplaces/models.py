"""Модели приложения «рабочие места»."""

from django.conf import settings
from django.db import models


class Workplace(models.Model):
    """Рабочее место: номер стола и привязанный сотрудник.

    Связь с сотрудником — «один к одному»: у каждого рабочего места
    не более одного сотрудника и наоборот.
    """

    table_number = models.PositiveIntegerField("Номер стола", unique=True)
    employee = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        verbose_name="Сотрудник",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="workplace",
    )
    description = models.TextField("Дополнительная информация", blank=True)

    class Meta:
        """Метаданные модели рабочего места."""

        verbose_name = "рабочее место"
        verbose_name_plural = "рабочие места"

    def __str__(self):
        """Строковое представление рабочего места."""
        return f"Стол №{self.table_number}"
