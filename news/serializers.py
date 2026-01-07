from rest_framework import serializers
from .models import NewsHeadline

class NewsHeadlineSerializer(serializers.ModelSerializer):
    class Meta:
        model = NewsHeadline
        fields = '__all__'
