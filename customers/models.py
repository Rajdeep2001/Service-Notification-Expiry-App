from django.db import models
from django.utils import timezone
from Authentication.models import User
from services.models import services

class Customers(models.Model):
	id=models.AutoField(primary_key=True)
	first_name=models.CharField(max_length=100)
	last_name=models.CharField(max_length=100)
	country=models.CharField(max_length=100)
	state=models.CharField(max_length=100)
	city=models.CharField(max_length=100)
	email=models.CharField(max_length=100)
	contact_no=models.CharField(max_length=15,null=True)
	activision_date=models.DateTimeField(default=timezone.now)
	date_create= models.DateTimeField(auto_now_add=True)
	user=models.ForeignKey(User, on_delete=models.CASCADE, related_name="customers" , null=True)
	service=models.ForeignKey(services,on_delete=models.SET_NULL, null=True)
	cart_id=models.IntegerField(null=True)

	@property
	def expiry_date(self):
		return self.activision_date + timezone.timedelta(minutes=self.service.expiry_date)

	@property
	def is_expired(self):
		return timezone.now()>self.expiry_date
class Meta:
	indexes=models.Index(fields=['first_name','email'])
	
	


