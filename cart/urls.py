from django.urls import path
from .views import view_cart,confirm

urlpatterns=[
	
	path('view_cart/',view_cart,name='view_cart'),
	path('delete_cart/<int:cart_id>',confirm,name='delete_cart')
]