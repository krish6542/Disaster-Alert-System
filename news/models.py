from django.db import models

class NewsHeadline(models.Model):
    title = models.CharField(max_length=255)
    link = models.URLField()
    source = models.CharField(max_length=100)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
