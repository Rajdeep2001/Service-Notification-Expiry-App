from django.db import models

# Create your models here.

class Cart(models.Model):
	id=models.AutoField(primary_key=True)
	first_name=models.CharField(max_length=100)
	last_name=models.CharField(max_length=100)
	email=models.EmailField(max_length=100)
	mobile_no=models.CharField(max_length=12)
	service_id=models.IntegerField(null=True)

