from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/reports/', include('reports.urls')),
    path('news/api/', include('news.urls')),
    path('analytics/api/', include('analytics.urls')),
    path('', include('core.urls')),
]
