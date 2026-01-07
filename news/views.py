from rest_framework import generics
from .models import NewsHeadline
from .serializers import NewsHeadlineSerializer

class NewsListView(generics.ListAPIView):
    queryset = NewsHeadline.objects.all().order_by('-timestamp')
    serializer_class = NewsHeadlineSerializer
