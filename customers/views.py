from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse,HttpResponseRedirect
from Authentication.models import User
from .models import Customers
from django.contrib.auth.decorators import login_required
from services.models import services
from cart.models import Cart
from django.utils.timezone import localtime
from django.core.mail import send_mail

@login_required(login_url="/auth/login")
def customers(request,service_id):
	current_user=request.user
	admin=current_user.role
	get_user=User.objects.get(id=current_user.id)
	get_service=services.objects.get(id=service_id)

	# customer = Customers.objects.filter(service=service_id)
	
	try:
		if request.method=="POST":
			first_name=request.POST.get("first_name")
			last_name=request.POST.get("last_name")
			email=request.POST.get("email")
			mobile_no=request.POST.get("mobile_no")

			create_cart=Cart.objects.create(first_name=first_name,last_name=last_name,email=email,mobile_no=mobile_no,service_id=service_id,user=current_user)
			print('data save to cart')
			return HttpResponseRedirect('/cart/view_cart/')

	except Exception as e:
		print("exception occured",e)

	return render(request,'customer_create.html',{'user_role':admin})

@login_required(login_url="/auth/login")
def get_customers(request):
	user=request.user
	admin=user.role

	if admin:
		get_customers=Customers.objects.all()
	else:
		get_customers=Customers.objects.filter(user=user)


	customer_data=[]

	for customer in get_customers:
		service=customer.service

		if service:
			expiry_date=customer.expiry_date
			print("expiry_date",expiry_date)
			is_expired=customer.is_expired
		else:
			expiry_date=None
			is_expired=None


		customer_data.append({

			'customer': customer,
            'service_name': service.service_name if service else None,
            'activation_date': localtime(customer.activision_date).strftime("%B %d, %Y at %I:%M %p")if service else None,
            'expiry_date': expiry_date,
            'is_expired': is_expired,
			
			})
	return render(request,'customers.html',{'customers':customer_data})

def post_notify(request,customer_id):
	get_customer=get_object_or_404(Customers,pk=customer_id)
	send_mail(
		subject='Service Expired',
		message= f'Hii,{get_customer.first_name}{get_customer.last_name},Your Service({get_customer.service.service_name})has Expired!',
		from_email= 'hello22brothers@gmail.com',
		recipient_list=[get_customer.email]
	)
	return HttpResponseRedirect('/customers/viewcustomers/')

