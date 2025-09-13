from django.db import models

# Create your models here.
from django.db import models

class Destination(models.Model):
    name = models.CharField(max_length=100)
    country = models.CharField(max_length=100)
    description = models.TextField()
    rating = models.FloatField(default=0.0)
    
    def __str__(self):
        return self.name

class TravelTip(models.Model):
    destination = models.ForeignKey(Destination, on_delete=models.CASCADE, related_name='tips')
    tip = models.TextField()

    def __str__(self):
        return f"Tip for {self.destination.name}"

