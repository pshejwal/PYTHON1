
from django.db import models

class EmployeeEntity(models.Model):
    name = models.CharField(max_length=100)
    salary = models.IntegerField()
    experience = models.IntegerField()
    location = models.CharField(max_length=100)

    def __str__(self):
        return self.name
