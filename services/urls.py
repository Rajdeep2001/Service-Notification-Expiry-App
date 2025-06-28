from django.urls import path
from .views import viewServices,createServices

urlpatterns=[
	
	path('createservice/',createServices),
	path('viewservices/',viewServices),
	# path('time/',test_time)
]