from django.urls import path
from .views import customers,get_customers,post_notify

urlpatterns=[
	
	path('createcustomers/<int:service_id>',customers, name='add_customer'),
	path('viewcustomers/',get_customers,name='viewCustomer'),
	path('postnotify/<int:customer_id>',post_notify,name='post_notify'),
]