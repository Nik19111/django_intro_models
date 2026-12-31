"""Панель администрирования приложения «сотрудники»."""

from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import Employee, Skill


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    """Панель управления навыками."""

    list_display = ("name",)
    search_fields = ("name",)


@admin.register(Employee)
class EmployeeAdmin(UserAdmin):
    """Панель управления сотрудниками на основе UserAdmin."""

    fieldsets = UserAdmin.fieldsets + (
        ("Сотрудник", {"fields": ("patronymic", "skills")}),
    )
    list_display = ("username", "first_name", "last_name", "patronymic")
    filter_horizontal = UserAdmin.filter_horizontal + ("skills",)
