from django.db import models

# Create your models here.

class Vehicle(models.Model):
    model_name = models.CharField(max_length=100)
    registration_number = models.CharField(max_length=50)
    vehicle_type = models.CharField(max_length=50)
    rent_per_day = models.CharField(max_length=20)

    def __str__(self):
        return self.model_name
