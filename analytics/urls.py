from django.urls import path
from .views import FrequencyView, SeverityView, RegionView, RiskView

urlpatterns = [
    path('freq/', FrequencyView.as_view(), name='freq'),
    path('severity/', SeverityView.as_view(), name='severity'),
    path('region/', RegionView.as_view(), name='region'),
    path('risk/', RiskView.as_view(), name='risk'),
]
