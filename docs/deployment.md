# Deployment

Copy `.env.example` to `.env`, set strong secret and database passwords, then run `docker compose up --build`. The backend runs migrations and static collection through the `backend` service command. In production, terminate TLS at a reverse proxy, use managed PostgreSQL/Redis, set `DJANGO_DEBUG=False`, configure allowed hosts/CORS/CSRF origins, persist Grafana and PostgreSQL volumes, and ship backups with point-in-time recovery.
