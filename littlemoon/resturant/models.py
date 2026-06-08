from django.db import models

# Create your models here.


class Booking(models.Model):
    first_name = models.CharField(max_length=225)
    last_name = models.CharField(max_length=225)
    guest_number = models.IntegerField()
    comment =  models.CharField(max_length=1000)


    def __str__ (self):
        return self.first_name + ' ' + self.last_name
    

class Menu(models.Model):
    name = models.CharField(max_length=225)
    price = models.IntegerField()