from django.db import models
from django.contrib.auth.models import User


class ProfileModel(models.Model):

    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
    ]
    
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile', null=True)
    name = models.CharField(max_length=100, null=True)
    age = models.IntegerField(null=True, help_text="Age in Years")
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES, null=True)
    height = models.FloatField(null=True, help_text="Height in cm")
    weight = models.FloatField(null=True, help_text="Weight in kg")
    bmr = models.FloatField(null=True)

    def __str__(self):
        return self.name
    

class CalorieConsumption(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='food_consumptions', null=True)
    item_name = models.CharField(max_length=200, null=True)
    calories = models.FloatField(help_text="Calories consumed", null=True)
    date = models.DateField(auto_now_add=True)
    
    def __str__(self):
        return self.item_name

