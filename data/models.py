from django.db import models

# Create your models here.


class User(models.Model):
    name = models.CharField(max_length=50)
    age = models.IntegerField()
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=50)
    address = models.CharField(max_length=50)


    def __str__(self):
        return f'{self.name}'