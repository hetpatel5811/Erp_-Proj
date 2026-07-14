from django.contrib import admin
from django.urls import include, path
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView
from django_prometheus import exports

urlpatterns = [
    path("admin/", admin.site.urls), path("metrics", exports.ExportToDjangoView), path("api/schema/", SpectacularAPIView.as_view(), name="schema"), path("api/docs/", SpectacularSwaggerView.as_view(url_name="schema")),
    path("api/v1/auth/", include("apps.accounts.urls")), path("api/v1/", include("apps.departments.urls")), path("api/v1/", include("apps.faculty.urls")), path("api/v1/", include("apps.students.urls")), path("api/v1/", include("apps.courses.urls")), path("api/v1/", include("apps.registrations.urls")), path("api/v1/", include("apps.attendance.urls")), path("api/v1/", include("apps.timetable.urls")), path("api/v1/", include("apps.examinations.urls")), path("api/v1/", include("apps.results.urls")), path("api/v1/", include("apps.fees.urls")), path("api/v1/", include("apps.hostel.urls")), path("api/v1/", include("apps.notifications.urls")), path("api/v1/", include("apps.analytics.urls")), path("api/v1/", include("apps.audit.urls")),
]
