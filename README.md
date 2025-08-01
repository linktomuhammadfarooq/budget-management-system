# Django + Celery Budget Management System

1. Clone repo & `cd` into folder.
2. Create/activate virtualenv.
3. Install: `pip install -r requirements.txt`
4. Make DB/migrate: `python manage.py migrate`
5. Create superuser (optional): `python manage.py createsuperuser`
6. Start Redis server locally (needed for Celery broker).
7. Run server: `python manage.py runserver`
8. In separate terminals:
   - Celery worker: `celery -A budget_system worker --loglevel=info`
   - Celery beat: `celery -A budget_system beat --loglevel=info`
9. Access Admin [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)

Project uses strict typing (see `mypy.ini`) and static typing everywhere.
