# Developer Guide

Backend commands run from `backend`: `python manage.py makemigrations`, `python manage.py migrate`, `pytest`, and `python manage.py createsuperuser`. Frontend commands run from `frontend`: `npm install`, `npm run dev`, and `npm test`. New business behavior belongs in an app `services.py`; views may not contain domain decisions. Add serializers, policies, tests, OpenAPI descriptions, and audit events with every endpoint.
