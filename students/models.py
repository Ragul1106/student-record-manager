from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=150)
    roll_no = models.CharField(max_length=30, unique=True)
    course = models.CharField(max_length=100)
    age = models.PositiveIntegerField()

    class Meta:
        ordering = ['name']

    def __str__(self):
        return f"{self.name} ({self.roll_no})"
