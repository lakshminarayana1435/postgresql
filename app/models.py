from django.db import models

# Create your models here.



class school(models.Model):
    scname=models.CharField(max_length=100)
    sclocation=models.CharField(max_length=100)

    def __str__(self):
        return self.scname
