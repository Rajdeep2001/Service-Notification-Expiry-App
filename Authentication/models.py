from django.db import models
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin
from django.utils import timezone
from .manager import UserManager


# Create your models 
class User(AbstractBaseUser , PermissionsMixin):
	username = None
	id=models.AutoField(primary_key=True)
	full_name = models.CharField(max_length=255)
	email = models.EmailField(max_length=255, unique=True)
	is_active = models.BooleanField(default=True)
	date_joined = models.DateTimeField(default=timezone.now)
	created_at = models.DateTimeField(auto_now_add=True)
	is_staff = models.BooleanField(default=False)
	password=models.CharField(max_length=255 ,null=True, blank=True)
	is_validate=models.BooleanField(default=False)
	otp=models.IntegerField(null=True)
	role=models.BooleanField(default=False)

	USERNAME_FIELD = "email"
	REQUIRED_FIELD=['full_name']
	objects =UserManager()

	class Meta:
		db_table = "user"


class TwoFactorAuth(models.Model):

	user=models.OneToOneField(User, on_delete=models.CASCADE)
	secret_key=models.CharField(max_length=32, blank=True, null=True)
	state_choice=((0,"Inactive"),(1,"Active"))
	user_state=models.IntegerField(choices=state_choice,blank=True, null=True)

	class Meta:
		db_table="TwoFactorAuth"
