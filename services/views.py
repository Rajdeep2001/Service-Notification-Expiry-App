from django.shortcuts import render
from customers.models import Customers
from .models import services
from django.utils.timezone import now
from datetime import datetime, timedelta,time as dt_time
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
import pytz

# Create your views here.
@login_required(login_url="/auth/login")
def createServices(request):
	current_user=request.user
	admin=current_user.role
	if not admin:
		return HttpResponse('Access Denied')

	if request.method=="POST":
		name=request.POST.get('name')
		price=request.POST.get('price')
		expiry_date=request.POST.get('expiry_date')
		print(name,price,expiry_date)

		# time_obj=datetime.striptime(expiry_date,"%H:%M").time()
		# today=now().date()
		# combine_time=datetime.combine(today,time_obj)
		create_service=services.objects.create(service_name=name,price=price,expiry_date=expiry_date)
		create_service.save()
		print("data save successfully")

	return render(request,'create_service.html')

@login_required(login_url="/auth/login")
def viewServices(request):
	current_user=request.user
	user_role=current_user.role

	get_services=services.objects.all()



	return render(request,'service.html',{'admin':user_role,'services':get_services})


# def test_time(request):
# 	local_tz = pytz.timezone('Asia/Kolkata')
# 	current_time_obj = now().astimezone(local_tz)
# 	current_time_int = int(current_time_obj.strftime('%H%M'))  # e.g., 1650

# 	print('today time', current_time_int)

# 	# Time from user input
# 	time_str = "17:20"
# 	time_obj = datetime.strptime(time_str, "%H:%M").time()

# 	# Combine with today's date
# 	today = now().date()
# 	combined_datetime = datetime.combine(today, time_obj)

# 	# Add 2 minutes
# 	final_datetime = combined_datetime + timedelta(hours=3,minutes=2)
# 	final_time_int = int(final_datetime.strftime('%H%M'))  # Convert to int like 1652

# 	print("final_time", final_time_int)

# 	# Compare
# 	if final_time_int < current_time_int:
# 	    print("expired")
# 	else:
# 	    print("not expired")

# 	return HttpResponse("test_time")