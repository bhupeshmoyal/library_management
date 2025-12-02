from django.db import models

# Create your models here.
class UserRegistration(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True, null=False)
    password = models.CharField(max_length=100)
    age = models.IntegerField()
    address = models.TextField()
    mobilenumber = models.CharField(max_length=15, null=False, unique=True)

    def __str__(self):
        return self.name
