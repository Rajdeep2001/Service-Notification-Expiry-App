from django.urls import path
from .views import Contacts,CreateContacts,renew_service

urlpatterns=[
	
	path('viewcontact/',Contacts.as_view()),
	path('createcontact/',CreateContacts.as_view()),
	path('renew/',renew_service)
]