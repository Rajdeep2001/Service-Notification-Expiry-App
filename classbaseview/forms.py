from django import forms
from customers.models import Customers

class RenewService(forms.ModelForm):
	class Meta:
		model=Customers
		fields=['service']

