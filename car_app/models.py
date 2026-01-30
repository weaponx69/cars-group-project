from django.db import models

# Create your models here.
class Car(models.Model):
    make = models.CharField(max_length=255)
    year = models.IntegerField(max_length=4)
    model = models.CharField(max_length=200)

    def __str__(self):
        return f'The make is {self.make} and the model is {self.model}'