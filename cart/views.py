from django.shortcuts import render,get_object_or_404,redirect
from django.http import HttpResponse,HttpResponseRedirect
from customers.models import Customers
from services.models import services
from .models import Cart
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from django.core.mail import send_mail
from django.utils.timezone import localtime
from customers.signals import notify_admin

@login_required
def view_cart(request):
	user=request.user
	admin=user.role
	if admin:
		cart_data_queryset=Cart.objects.all()
	else:
		cart_data_queryset=Cart.objects.filter(user=user)
	cart_data=[]
	for cart in cart_data_queryset:
		service_details=services.objects.get(id=cart.service_id)
		cart_obj={
			'cart_id':cart.id,
			'first_name':cart.first_name,
			'last_name':cart.last_name,
			'email':cart.email,
			'mobile_no':cart.mobile_no,
			'service_name':service_details.service_name,
			'service_price':service_details.price,
			'expiry_date':service_details.expiry_date,
			'confirm':cart.confirm
		}
		cart_data.append(cart_obj)

	return render(request,'cart.html',{'carts':cart_data})

@login_required
def confirm(request,cart_id):
	user=request.user
	cart_item=get_object_or_404(Cart,pk=cart_id)
	cart_item.confirm=True
	cart_item.save()

	service = get_object_or_404(services, id=cart_item.service_id)

	current_user=request.user

	create_customer=Customers.objects.create(first_name=cart_item.first_name,last_name=cart_item.last_name,email=cart_item.email,contact_no=cart_item.mobile_no,service=service,activision_date=timezone.now(),user=user,cart_id=cart_id)
	create_customer.save()
	print("customer along with service add successfully")
	send_mail(

		subject='Service Creation Message',
		message= f'Hii,{cart_item.first_name} {cart_item.last_name},Your Service({service.service_name})has been created successfully, and your subscription will ends on {localtime(create_customer.expiry_date).strftime("%B %d, %Y at %I:%M %p")}',
		from_email= 'hello22brothers@gmail.com',
		recipient_list=[cart_item.email]
	)
	return HttpResponseRedirect('/cart/view_cart/')



