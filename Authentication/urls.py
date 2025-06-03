from django.contrib import admin
from django.urls import path
from .views import userRegister,userLogin

urlpatterns=[
	path('admin/', admin.site.urls),
	path('login/',userLogin),
	path('register/',userRegister)
]