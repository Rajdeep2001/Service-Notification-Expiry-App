from django.urls import path
from .views import view_cart,confirm

urlpatterns=[
	
	path('view_cart/',view_cart,name='view_cart'),
	path('confirm_cart/<int:cart_id>',confirm,name='confirm_cart')
]