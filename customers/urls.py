from django.urls import path
from .views import customers,get_customers

urlpatterns=[
	
	path('createcustomers/<int:service_id>',customers, name='add_customer'),
	path('viewcustomers/',get_customers)
]