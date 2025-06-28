from django.db import models
from django.utils import timezone
from customers.models import Customers

class services(models.Model):
	id=models.AutoField(primary_key=True)
	service_name=models.CharField(max_length=20)
	price=models.IntegerField(null=True)
	expiry_date=models.IntegerField(null=True)
	customers=models.ManyToManyField(Customers, related_name='services')
