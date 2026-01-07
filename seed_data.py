import os
import django
import random
from datetime import datetime, timedelta
from django.utils import timezone

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'disaster_project.settings')
django.setup()

from reports.models import DisasterReport
from news.models import NewsHeadline

def seed():
    print("Clearing old data...")
    DisasterReport.objects.all().delete()
    NewsHeadline.objects.all().delete()

    print("Seeding new data...")
    
    # Generate 50+ reports
    severities = ['HIGH', 'MEDIUM', 'LOW']
    incident_types = ['Flood', 'Earthquake', 'Wildfire', 'Hurricane', 'Landslide']
    
    reports = []
    base_lat, base_lng = 20.5937, 78.9629

    for i in range(100):
        # Random location WORLDWIDE
        lat = random.uniform(-60, 80) # Avoid extreme poles for better map visibility
        lng = random.uniform(-180, 180)
        
        # Random time in last 30 days
        days_ago = random.randint(0, 30)
        time = timezone.now() - timedelta(days=days_ago)
        
        sev = random.choice(severities)
        typ = random.choice(incident_types)
        
        DisasterReport.objects.create(
            title=f"{typ} in Region {random.randint(1, 100)}",
            severity=sev,
            latitude=lat,
            longitude=lng,
            timestamp=time,
            is_verified=random.choice([True, True, False]), # Mostly verified
            summary=f"Automated report for {typ}. Severity assessed as {sev}."
        )

    # News
    news = [
        {"title": "Global Warming Impact on Monsoons", "link": "https://example.com/1", "source": "Reuters"},
        {"title": "New AI Tech for Quake Prediction", "link": "https://example.com/2", "source": "TechCrunch"},
        {"title": "Emergency Protocols Updated", "link": "https://example.com/3", "source": "GovT"},
        {"title": "Relief Funds Distributed", "link": "#", "source": "Local News"},
        {"title": "Volunteer Groups Mobilize", "link": "#", "source": "NGO Wire"},
    ]

    for n in news:
        NewsHeadline.objects.create(
            title=n['title'],
            link=n['link'],
            source=n['source']
        )
    
    print(f"Database seeded with {DisasterReport.objects.count()} reports and {NewsHeadline.objects.count()} news items!")

if __name__ == '__main__':
    seed()
