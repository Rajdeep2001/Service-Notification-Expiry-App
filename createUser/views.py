from django.shortcuts import render,get_object_or_404,redirect
from django.http import HttpResponse,HttpResponseRedirect
from Authentication.models import User
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required
@login_required
def getUsers(request):
	current_user=request.user
	admin=current_user.role

	if not admin:
		return HttpResponse("access denied")

	search=request.POST.get("search_user",None)
	user=User.objects.all().order_by('id')
	pagination=Paginator(user,10)
	page_number=request.GET.get('page')
	userdatafinal=pagination.get_page(page_number)
	search_user=None
	if search:
		search_user=user.filter(full_name__icontains=search.strip())

	return render(request,'user.html',{"users":userdatafinal,"find_user":search_user})

def delete_user(request,user_id):
	get_user=get_object_or_404(User,pk=user_id)
	get_user.delete()
	return redirect('users')

