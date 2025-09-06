from django.shortcuts import render
from django.views import View
from .models import Contact
from .forms import RenewService
from django.http import HttpResponse
#from django.shortcuts import get_object_or_404
# Create your views here.

class Contacts(View):
	def get(self,request):
		get_contact=Contact.objects.all()
		return render(request,'classview_contact.html',{'contacts':get_contact})

	
class CreateContacts(View):
	def get(self, request):
		return render(request, 'classview.html')
	def post(self,request):
		name=request.POST.get('name')
		email=request.POST.get('email')
		message=request.POST.get('message')

		create_contact=Contact.objects.create(name=name,email=email,message=message)
		print("data inserted successfully")
		return render(request,'classview.html')

def renew_service(request):
	if request.method=="POST":
		form=RenewService(request.Post)
		if form.is_valid():
			form.save()
			return HttpResponse('form save')
	else:
		form=RenewService()
	return render(request,'renew.html',{'form':form})

