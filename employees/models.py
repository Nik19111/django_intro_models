"""Модели приложения «сотрудники»."""

from django.contrib.auth.models import AbstractUser
from django.db import models


class Skill(models.Model):
    """Навык сотрудника: название и описание."""

    name = models.CharField("Название", max_length=100, unique=True)
    description = models.TextField("Описание", blank=True)

    class Meta:
        """Метаданные модели навыка."""

        verbose_name = "навык"
        verbose_name_plural = "навыки"

    def __str__(self):
        """Строковое представление навыка."""
        return self.name


class Employee(AbstractUser):
    """Пользовательская модель сотрудника на основе AbstractUser.

    Расширяет стандартную модель пользователя Django: добавляет
    отчество и связь «многие ко многим» с навыками.
    """

    patronymic = models.CharField("Отчество", max_length=150, blank=True)
    skills = models.ManyToManyField(
        Skill,
        verbose_name="Навыки",
        blank=True,
        related_name="employees",
    )

    class Meta:
        """Метаданные модели сотрудника."""

        verbose_name = "сотрудник"
        verbose_name_plural = "сотрудники"

    def __str__(self):
        """Строковое представление сотрудника."""
        full_name = f"{self.last_name} {self.first_name}".strip()
        return full_name if full_name else self.username
