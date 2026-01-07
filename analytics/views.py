from rest_framework.views import APIView
from rest_framework.response import Response
from django.db.models import Count
from django.utils.decorators import method_decorator
from django.views.decorators.cache import cache_page
from django.db.models.functions import TruncDate
from reports.models import DisasterReport

# Cache for 5 minutes
@method_decorator(cache_page(60 * 5), name='dispatch')
class FrequencyView(APIView):
    def get(self, request):
        # Optimized grouping by date using TruncDate
        data = DisasterReport.objects.annotate(date=TruncDate('timestamp'))\
            .values('date')\
            .annotate(count=Count('id'))\
            .order_by('date')
        return Response(list(data))

@method_decorator(cache_page(60 * 5), name='dispatch')
class SeverityView(APIView):
    def get(self, request):
        data = DisasterReport.objects.values('severity').annotate(count=Count('id'))
        return Response(list(data))

@method_decorator(cache_page(60 * 5), name='dispatch')
class RegionView(APIView):
    def get(self, request):
        # In a real app, we would use GeoDjango's spatial queries here.
        # For efficiency in this demo, we return a summary.
        return Response([
            {"region": "North", "count": DisasterReport.objects.filter(latitude__gt=20).count()},
            {"region": "South", "count": DisasterReport.objects.filter(latitude__lte=20).count()}
        ])

@method_decorator(cache_page(60 * 5), name='dispatch')
class RiskView(APIView):
    def get(self, request):
        # Simple risk logic based on recent high severity reports
        high_count = DisasterReport.objects.filter(severity='HIGH').count()
        total = DisasterReport.objects.count()
        prob = (high_count / total * 100) if total > 0 else 0
        
        level = "Low"
        if prob > 50: level = "High"
        elif prob > 20: level = "Medium"

        return Response({"probability": round(prob, 1), "level": level})
