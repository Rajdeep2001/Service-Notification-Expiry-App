from django.shortcuts import render,get_object_or_404,redirect
from django.http import HttpResponse,HttpResponseRedirect
from customers.models import Customers
from services.models import services
from .models import Cart
from django.contrib.auth.decorators import login_required

def view_cart(request):
	cart_data_queryset=Cart.objects.all()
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
			'expiry_date':service_details.expiry_date
		}
		cart_data.append(cart_obj)

	return render(request,'cart.html',{'carts':cart_data})

@login_required
def confirm(request,cart_id):
	cart_item=get_object_or_404(Cart,pk=cart_id)
	current_user=request.user
	create_customer=Customers.objects.create(first_name=cart_item.first_name,last_name=cart_item.last_name,email=cart_item.email,contact_no=cart_item.mobile_no,user=current_user)
	service_id=cart_item.service_id
	get_service=services.objects.get(id=service_id)
	get_service.customers.add(create_customer)
	create_customer.save()
	print("customer along with service add successfully")
	cart_item.delete()
	return HttpResponseRedirect('/cart/view_cart/')



