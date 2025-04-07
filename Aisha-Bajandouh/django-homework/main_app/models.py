from django.db import models
class Plant(models.Model):
    type = models.CharField(max_length=100)
    watering = models.TextField(max_length=300)
    last_watring = models.DateTimeField()
    temperature = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.type}"
# Create your models here.
