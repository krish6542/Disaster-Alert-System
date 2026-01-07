from rest_framework import generics
from .models import DisasterReport
from .serializers import DisasterReportSerializer

class VerifiedReportsView(generics.ListAPIView):
    serializer_class = DisasterReportSerializer

    def get_queryset(self):
        return DisasterReport.objects.filter(is_verified=True).order_by('-timestamp')

class UnverifiedReportsView(generics.ListAPIView):
    serializer_class = DisasterReportSerializer

    def get_queryset(self):
        return DisasterReport.objects.filter(is_verified=False).order_by('-timestamp')
