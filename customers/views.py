from django.shortcuts import render
from django.http import HttpResponse,HttpResponseRedirect
from Authentication.models import User
from .models import Customers
from django.contrib.auth.decorators import login_required
from services.models import services
from cart.models import Cart

@login_required(login_url="/auth/login")
def customers(request,service_id):
	current_user=request.user
	admin=current_user.role
	get_user=User.objects.get(id=current_user.id)
	get_service=services.objects.get(id=service_id)

	customer = Customers.objects.filter(services__id=service_id)
	
	try:
		if request.method=="POST":
			first_name=request.POST.get("first_name")
			last_name=request.POST.get("last_name")
			email=request.POST.get("email")
			mobile_no=request.POST.get("mobile_no")

			create_cart=Cart.objects.create(first_name=first_name,last_name=last_name,email=email,mobile_no=mobile_no,service_id=service_id)
			print('data save to cart')

			# request.session['userdata']={
			# 	'first_name':first_name,
			# 	'last_name':last_name,
			# 	'email':email,
			# 	'mobile_no':mobile_no,
			# 	'service_id':service_id,
			# }
			print(email,last_name)
			return HttpResponseRedirect('/cart/view_cart/')

			# create_customers=Customers.objects.create(first_name=first_name,last_name=last_name,email=email,contact_no=mobile_no, user=get_user)
			# get_service.customers.add(create_customers)
			# create_customers.save()
			# print('customers with service id added')

			# print("data save sucessfully to customer table")

	except Exception as e:
		print("exception occured",e)

	return render(request,'customer_create.html',{'user_role':admin})

@login_required(login_url="/auth/login")
def get_customers(request):
	user=request.user
	admin=user.role

	if admin:
		get_customers=Customers.objects.all()
		return render (request,'customers.html',{'customers':get_customers})
	get_user=User.objects.get(id=user.id)
	get_customers=get_user.customers.all()
	return render (request,'customers.html',{'customers':get_customers})



