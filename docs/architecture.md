# University ERP Architecture

## System design

The University ERP is a Django modular monolith with bounded-context Django apps. HTTP and WebSocket adapters are intentionally thin: they authenticate, authorize, validate transport concerns, and call application services. Domain rules reside in services; repositories encapsulate reusable persistence queries. PostgreSQL is the transactional system of record, Redis backs caching, channels and Celery, and PySpark performs scheduled analytical aggregation.

```mermaid
flowchart LR
  UI[React SPA] -->|REST /api/v1| API[Django REST adapters]
  UI <-->|WebSocket| WS[Channels consumers]
  API --> S[Application services]
  WS --> S
  S --> R[Repositories / Django ORM]
  R --> PG[(PostgreSQL)]
  S --> Q[Celery tasks]
  Q --> Redis[(Redis)]
  Q --> Spark[PySpark jobs]
  API --> Metrics[Prometheus metrics]
  API --> Logs[Loki]
```

## Bounded contexts

`accounts` owns identities, sessions, roles and security events. `departments`, `faculty`, `students`, `courses`, and `registrations` own academic master data and enrollment. `timetable`, `attendance`, `examinations`, and `results` own the academic lifecycle. `fees` and `hostel` own operational records. `notifications`, `audit`, and `analytics` are cross-cutting contexts. `core` provides shared base classes, exception handling, pagination, permissions, and transaction utilities.

## API conventions

All endpoints are rooted at `/api/v1/`, use JWT bearer authentication, page-number pagination, `search`, `ordering`, and django-filter query parameters. Errors use RFC-7807-inspired `{code, detail, fields, request_id}` envelopes. OpenAPI is served at `/api/schema/` and Swagger at `/api/docs/`. Mutations are auditable and run in database transactions.

## Permission model

Each authenticated user receives one or more `UserRole` assignments, optionally scoped to a department. A role contains `RolePermission` records granting actions on resource codes. API policy checks role permissions first and object scope second. Super Admin bypasses normal permission lookup; University Admin is institution-wide; Department Head is department-scoped; Faculty is assigned-course scoped; Staff is explicit permission scoped; Student is self-scoped.

## Security and operations

Short-lived access JWTs and rotated refresh JWTs are used. Login is throttled; failed logins lock an account temporarily; passwords use Django validators and Argon2. Security headers, CSRF trusted origins, validation serializers, ORM parameterization, structured logs, CORS allowlists, secure cookies, and audit events are configured. Production secrets are environment-only.

## Data and query strategy

Every business record uses UUID primary keys, immutable timestamps, and database constraints. Foreign-key columns are indexed by PostgreSQL; composite indexes cover common tenant-like departmental dashboards, date ranges, status reports, and course enrollment lookups. `select_related` is used for singular relationships and `prefetch_related` for collections. High-volume attendance and audit queries are date-indexed and exposed through aggregation endpoints; analytics writes materialized KPI snapshots outside request paths.

## Analytics and monitoring

Celery Beat schedules PySpark jobs for attendance, grades, faculty/department performance, collections, and student-risk scores. Jobs write versioned `AnalyticsSnapshot` records. Django exposes Prometheus metrics via `django-prometheus`; Prometheus, Grafana, Loki, PostgreSQL exporter and Redis exporter are provisioned through Compose. Dashboard KPIs are authorization-filtered.
