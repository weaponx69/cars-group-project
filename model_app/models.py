from django.db import models
from car_app.models import Car

# Create your models here.
class veh_class(models.Model):
    veh_type = models.CharField(max_length=200)
    doors= models.IntegerField()
    drive_train = models.CharField(max_length=200)
    car = models.ForeignKey(Car, related_name="veh_class")

    def __str__(self):
        return self.veh_type
    
