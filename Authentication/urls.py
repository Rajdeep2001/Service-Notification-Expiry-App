from django.contrib import admin
from django.urls import path
from .views import userRegister,userLogin,user_otp,twoFactorAuth,forgotPassword
from django.contrib.auth import views as auth_views

urlpatterns=[
	path('admin/', admin.site.urls),
	path('login/',userLogin, name="login"),
	path('register/',userRegister),
	path('verification/',user_otp),
	path('loginverification/',twoFactorAuth),
	path('forgotpassword/',forgotPassword),
	path('logout/',auth_views.LogoutView.as_view(next_page='/auth/login/'),name='logout')
] 