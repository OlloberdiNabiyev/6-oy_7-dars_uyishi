from django.db import models

class Brand(models.Model):
    name = models.CharField(max_length=150)

    def __str__(self):
        return f'{self.name}'

class Car(models.Model):
    name = models.CharField(max_length=150)
    colour = models.CharField(max_length=30)
    image = models.ImageField(upload_to='images/')

    brand = models.ForeignKey(Brand,on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.name}'