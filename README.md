# django_intro_models

Учебный проект Django: модели сотрудников и рабочих мест,
пользовательская модель пользователя и панель администрирования.

## Запуск

```bash
pip install -r requirements.txt
python manage.py makemigrations employees workplaces
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Админка доступна по адресу http://127.0.0.1:8000/admin/
