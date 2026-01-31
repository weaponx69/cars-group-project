from django.db import models

# Create your models here.
class Car(models.Model):
    make = models.CharField(max_length=255)
    model = models.CharField(max_length=200)
    year = models.IntegerField()
    doors = models.IntegerField(null=True, blank=True)
    drive_train = models.CharField(max_length=200, null=True, blank=True)
    veh_type = models.CharField(max_length=200, null=True, blank=True)

    def __str__(self):
        return f'The make is {self.make} and the model is {self.model}'