from django.db import models
from django.contrib.auth.models import User

class Tools(models.Model):
    name = models.CharField(max_length=50)
    purpose = models.TextField(max_length=500)

    def __str__(self):
        return self.name
    

class Plant(models.Model):
    IN_OUT = [
        ('I', 'Indoor'),
        ('O', 'Outdoor'),
    ]

    type = models.CharField(max_length=100)
    watering = models.TextField(max_length=300)
    temperature = models.CharField(max_length=100)
    in_out = models.CharField(
        max_length= 20,
        choices= IN_OUT,
        default= IN_OUT[0][0] #we could put 'B' but this will update if we change the meals Tuple 

    )   

    tools = models.ManyToManyField(Tools) 

    user = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.type}"
    
class LastWatring(models.Model):
    date = models.DateField()

    
    plant = models.ForeignKey(Plant, on_delete= models.CASCADE) #fk for the cat that relate to/ in case of deleteing cat it'll delete it also from feeding 

    def __str__(self):
        return f'Last watring on {self.date}'
    class Meta:
        ordering = ['-date']
    




# Create your models here.
