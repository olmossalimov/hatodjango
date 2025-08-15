from django.db import models

class Person(models.Model):
    first_name = models.CharField(max_length=120)
    last_name = models.CharField(max_length=120)
    photo = models.ImageField(upload_to='people_photos/')
    phone = models.CharField(max_length=120)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

