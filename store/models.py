

from django.db import models


# Create your models here.
class Product(models.Model):
    # product_id = models.AutoField()
    product_name = models.CharField(max_length=300)
    desc = models.CharField(max_length = 1000)
    category = models.CharField(max_length = 100)
    price = models.IntegerField()
    image = models.ImageField(upload_to='', default='')

class Order(models.Model):
    # product =models.ForeignKey(Product, on_delete=models.CASCADE)
    qty = models.IntegerField(default=1)
    name =models.CharField(max_length=300)
    email = models.CharField(max_length=300)
    contact =models.CharField(max_length=300)
    address = models.CharField(max_length=300)
    country =models.CharField(max_length=300)
    city = models.CharField(max_length=300)
    state = models.CharField(max_length=300)
    pin = models.CharField(max_length=300)
    book = models.CharField(max_length=300,default='')
