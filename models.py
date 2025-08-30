from django.db import models

class Form(models.Model):
    username=models.CharField(max_length=150)
    password=models.CharField(max_length=150)

    def __str__ (self):
        return self.username

# Create your models here.
