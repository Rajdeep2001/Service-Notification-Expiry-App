from django.shortcuts import render
from django.http import HttpResponse,HttpResponseRedirect
from django.contrib.auth import login,authenticate
from django.contrib.auth.models import User
from django.contrib.auth import get_user_model
from django.contrib.auth.hashers import make_password

def userLogin(request):
	try:
		print('before if and inside try')
		if request.method=='POST':
			print('before email and inside if')
			email=request.POST.get('email')
			password=request.POST.get('password')
			print(email)

			if not email or not password:
		 		return render(request,'login.html',{'error':True})

			get_user=authenticate(request, username=email, password=password)
			if get_user is not None:
				login(request,get_user)
				print("Login Successfull")
				return HttpResponseRedirect('/dashboard/viewdashboard/')

			else:
				return HttpResponseRedirect('/auth/login/')

	except Exception as e:
		print("Exception raised",e)

	return render(request,"login.html")


def userRegister(request):
	try:
		if request.method == 'POST':
			name=request.POST.get('fullName',None)
			email=request.POST.get('email',None)
			password=request.POST.get('Password',None)
			passw=make_password(password)
			User = get_user_model()

			if not name or not email or not password:
			 	return render(request,'registration.html',{'error':True})

			existed_email= User.objects.get(email=email)

			if email==existed_email:
				print("true")

				return render(request,'registration.html',{'existed_email_error':True})

			
			create_user=User.objects.create(email=email,password=passw,full_name=name)
			print("Created User: ", create_user)
			create_user.save()
			return HttpResponseRedirect('/auth/login/')

	except Exception as e:
		print("Exception Raised: ", e)

	return render(request,'registration.html')
