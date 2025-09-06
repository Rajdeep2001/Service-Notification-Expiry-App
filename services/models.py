from django.db import models
from django.utils import timezone

class services(models.Model):
	id=models.AutoField(primary_key=True)
	service_name=models.CharField(max_length=20)
	price=models.IntegerField(null=True)
	expiry_date=models.IntegerField(null=True)

	def __str__(self):
		return self.service_name
	# customers=models.ManyToManyField(Customers, related_name='services')
