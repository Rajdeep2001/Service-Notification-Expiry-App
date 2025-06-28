from django.db import models
from django.utils import timezone
from Authentication.models import User

class Customers(models.Model):
	id=models.AutoField(primary_key=True)
	first_name=models.CharField(max_length=100)
	last_name=models.CharField(max_length=100)
	country=models.CharField(max_length=100)
	state=models.CharField(max_length=100)
	city=models.CharField(max_length=100)
	email=models.CharField(max_length=100)
	contact_no=models.CharField(max_length=15,null=True)
	date_create= models.DateTimeField(default=timezone.now)
	user=models.ForeignKey(User, on_delete=models.CASCADE, related_name="customers" , null=True)


