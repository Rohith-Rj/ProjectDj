from django.db import models

# Create your models here.

class Student(models.Model):        #django model
    name = models.CharField(max_length=100, default=0)      #name field with 100 character length and default 0 value
    ad_num = models.IntegerField()                          #ad_num field with integer data type


class Product(models.Model):        #Model Form(Mostly used than django form)
    name = models.CharField(max_length=100)
    description = models.CharField(max_length=200)
    quantity = models.IntegerField()
    image = models.ImageField(upload_to='gallery/', default=0)      #To store medias
    documents = models.FileField(upload_to='docs/', default=0)        #To store documents

