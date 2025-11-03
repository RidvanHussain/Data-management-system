from django.db import models
from django.contrib.auth.models import User

class Employee(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)  # Link to auth user
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    department = models.CharField(max_length=50)
    position = models.CharField(max_length=50)
    address = models.TextField(blank=True)
    hire_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.name