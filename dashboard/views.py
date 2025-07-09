from django.shortcuts import render,get_object_or_404
from django.http import HttpResponse,HttpResponseRedirect
from django.contrib.auth.decorators import login_required
from Authentication.models import User
from customers.models import Customers
from services.models import services
from cart.models import Cart
from .utils import format_time_ago
from django.utils import timezone
from datetime import timedelta
from django.core.mail import send_mail


@login_required(login_url="/auth/login")
def dashboard(request):
	current_user=request.user
	admin=current_user.role

	# if not admin:
	# 	return HttpResponse("Access Denied")

	total_users=User.objects.count()
	total_customers=Customers.objects.count()
	cart_items=Cart.objects.count()
	get_customers=Customers.objects.all()
	active_service=0

	for customer in get_customers:
		if not customer.is_expired:
			active_service=active_service+1

	new_user=User.objects.all().order_by('-date_joined').first()
	new_user_name=new_user.full_name
	user_time_diff=timezone.now()-new_user.created_at
	time_data=format_time_ago(user_time_diff)

	user_context={
		'new_user_name':new_user_name,
		'time_data':time_data
	}

	latest_order=Customers.objects.all().order_by('-activision_date').first()
	get_latest_order_id=latest_order.cart_id
	get_latest_order__name=latest_order.service.service_name
	latest_order_time_diff=timezone.now()-latest_order.activision_date
	latest_order_tiem_data=format_time_ago(latest_order_time_diff)
	
	latest_order_context={
		'get_latest_order_id':get_latest_order_id,
		'get_latest_order__name':get_latest_order__name,
		'latest_order_tiem_data':latest_order_tiem_data
	}

	context={
	"total_users":total_users,
	"total_customers":total_customers,
	"current_user":current_user.full_name,
	"user_role":admin,
	"cart_items":cart_items,
	"active_service":active_service
	}

	now = timezone.now()

	next_15_min = now + timedelta(minutes=9)
	expiring_customers=[]
	for customer in get_customers:
		if customer.expiry_date > now and customer.expiry_date <= next_15_min:
			expiring_customers.append(customer)
	expiring_customers= expiring_customers[:3]

	past_30_days = now - timedelta(hours=6)
	expired_customers = []
	for exp_customer in get_customers:
		if past_30_days <= exp_customer.expiry_date <= now:
			expired_customers.append(customer)

	expired_customers = expired_customers[:3]

	final_context = {**context, **user_context, **latest_order_context,'expiring_customers':expiring_customers,'expired_customers':expired_customers}
	return render(request,'dashboard.html',final_context)


def db_post_notify(request,customer_id):
	get_customer=get_object_or_404(Customers,pk=customer_id)
	send_mail(
		subject='Service Expired',
		message= f'Hii,{get_customer.first_name} {get_customer.last_name},Your Service({get_customer.service.service_name})has Expired!',
		from_email= 'hello22brothers@gmail.com',
		recipient_list=[get_customer.email]
	)
	return HttpResponseRedirect('/dashboard/viewdashboard/')

def db_pre_notify(request,customer_id):
	get_customer=get_object_or_404(Customers,pk=customer_id)
	send_mail(
		subject='Service Expired',
		message= f'Hii,{get_customer.first_name} {get_customer.last_name},Your Service({get_customer.service.service_name})will Expire in next 15 days',
		from_email= 'hello22brothers@gmail.com',
		recipient_list=[get_customer.email]
	)
	return HttpResponseRedirect('/dashboard/viewdashboard/')




