from django.http import HttpResponse
class UserBlock:
	def __init__(self,get_response):
		self.get_response=get_response
		self.email='hello.world@gmail.com'

	def __call__(self,request):
		if request.method=="POST":
			email=request.POST.get('email')

			if email==self.email:
				return HttpResponse('access denied')

		return self.get_response(request)
