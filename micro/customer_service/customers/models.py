from django.db import models

class Customer(models.Model):
    id = models.CharField(primary_key=True, max_length=50)
    userName = models.CharField(max_length=100)
    password = models.CharField(max_length=255)
    phoneNumber = models.CharField(max_length=15)
    dob = models.DateField()

    def __str__(self):
        return self.userName
