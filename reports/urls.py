from django.urls import path
from .views import VerifiedReportsView, UnverifiedReportsView

urlpatterns = [
    path('verified/', VerifiedReportsView.as_view(), name='verified-reports'),
    path('unverified/', UnverifiedReportsView.as_view(), name='unverified-reports'),
]
