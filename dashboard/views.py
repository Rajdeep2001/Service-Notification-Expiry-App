from django.shortcuts import render
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from Authentication.models import User
from customers.models import Customers

@login_required(login_url="/auth/login")
def dashboard(request):
	current_user=request.user
	admin=current_user.role

	# if not admin:
	# 	return HttpResponse("Access Denied")

	total_users=User.objects.count()
	total_customers=Customers.objects.count()
	context={
		"total_users":total_users,
		"total_customers":total_customers,
		"current_user":current_user.full_name,
		"user_role":admin
	}
	return render(request,'dashboard.html',context)
