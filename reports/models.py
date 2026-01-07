from django.db import models

class DisasterReport(models.Model):
    SEVERITY_CHOICES = [
        ('HIGH', 'High'),
        ('MEDIUM', 'Medium'),
        ('LOW', 'Low'),
    ]

    title = models.CharField(max_length=200)
    severity = models.CharField(max_length=10, choices=SEVERITY_CHOICES, db_index=True)
    latitude = models.FloatField()
    longitude = models.FloatField()
    timestamp = models.DateTimeField(auto_now_add=True, db_index=True)
    is_verified = models.BooleanField(default=False, db_index=True)
    summary = models.TextField()
    
    def __str__(self):
        return f"{self.title} ({self.severity})"
