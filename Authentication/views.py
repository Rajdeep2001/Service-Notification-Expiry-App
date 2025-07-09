from django.shortcuts import render,get_object_or_404
from django.http import HttpResponse,HttpResponseRedirect
from django.contrib.auth import login,authenticate
from django.contrib.auth.models import User
from django.contrib.auth import get_user_model
from django.contrib.auth.hashers import make_password
from django.core.mail import send_mail
import random,pyotp,qrcode,io,base64
from .models import TwoFactorAuth

def userLogin(request):
	try:
		print('before if and inside try')
		if request.method=='POST':
			print('before email and inside if')
			email=request.POST.get('email')
			password=request.POST.get('password')
			print(email)
			
			if not email or not password:
		 		return render(request,'login.html',{'error':True})

			get_user=authenticate(request, username=email, password=password)

			if get_user is not None:
				request.session["pre_2fa_user"]={'user_id':get_user.id,'user_role':get_user.role}
				# print("Login Successfull")
				return HttpResponseRedirect('/auth/loginverification')
			else:
				return HttpResponseRedirect('/auth/login/')

	except Exception as e:
		print("Exception raised",e)

	return render(request,"login.html")


def twoFactorAuth(request):
	pre_2fa_user= request.session.get("pre_2fa_user")
	user_id=pre_2fa_user['user_id']
	admin=pre_2fa_user['user_role']

	if not user_id:
		return redirect("/auth/login")
	User=get_user_model()
	user = User.objects.get(id=user_id)
	twofa, _ = TwoFactorAuth.objects.get_or_create(user=user)

	if not twofa.secret_key:
		secret = pyotp.random_base32()
		twofa.secret_key = secret
		twofa.user_state = 0 
		twofa.save()

	qr_code_base64 = None
	if twofa.user_state==0:
		totp = pyotp.TOTP(twofa.secret_key)
		uri = totp.provisioning_uri(name=user.email, issuer_name="MyDjangoApp")
		img = qrcode.make(uri)
		buf = io.BytesIO()
		img.save(buf, format='PNG')
		qr_code_img = buf.getvalue()
		qr_code_base64 = base64.b64encode(qr_code_img).decode('utf-8')

	if request.method == "POST":
		otp = request.POST.get("otp")
		totp = pyotp.TOTP(twofa.secret_key)

		if totp.verify(otp):
			twofa.user_state = 1
			twofa.save()
			login(request,user)
			request.session.pop('pre_2fa_user', None)
			if not admin:
				return HttpResponseRedirect('/customers/viewcustomers/')
			else:
				return HttpResponseRedirect("/dashboard/viewdashboard")
		else:
			return render(request, "2fa_verification.html",{ "error": "Invalid OTP","qr_code_base64": qr_code_base64})
	return render(request, "2fa_verification.html",{"qr_code_base64": qr_code_base64})



	

def userRegister(request):
	try:
		if request.method == 'POST':
			name=request.POST.get('fullName',None)
			email=request.POST.get('email',None)
			password=request.POST.get('Password',None)
			passw=make_password(password)
			role=request.POST.get('role')
			print(name,role)
			user_role=False
			print(user_role)

			if role != "User":
				user_role=True
				print(user_role)
			
			User = get_user_model()

			if not name or not email or not password:
			 	return render(request,'registration.html',{'error':True})

			if User.objects.filter(email=email).exclude(otp=None).exists():
				print("email exists")
				return render(request,'registration.html',{'existed_email_error':True})

			# user_check = User.objects.filter(email=email).first()
			# if user_check is not None:
			# 	user_check.delete

			random_number=str(random.randint(10000,99999))

			# create_user=User.objects.create(email=email,password=passw,full_name=name,otp=random_number)
			# create_user.save()
			
			send_mail(
			 	subject='Email Verification OTP',
			 	message= f'Your 6 digit otp is {random_number}.Do not share this OTP with any one',
			 	from_email= 'hello22brothers@gmail.com',
			 	recipient_list=[email]
			)

			request.session["temp_user"] = {

				'name':name,
				'email':email,
				'password':passw,
				'otp':random_number,
				'user_role':user_role
			}
			print(request.session['temp_user'])

			return HttpResponseRedirect('/auth/verification/')

	except Exception as e:
		print("Exception Raised: ", e)

	return render(request,'registration.html')


def user_otp(request):

	User=get_user_model()
	temp_user= request.session.get('temp_user')

	if request.method=="POST":
		otp=request.POST.get("otp")
		#email=request.POST.get('email')

		#user=User.objects.get(email=email)

		#existed_otp=user.otp
		
		if otp==temp_user['otp']:
		 	create_user=User.objects.create(email=temp_user['email'],password=temp_user['password'],full_name=temp_user['name'],role=temp_user['user_role'])
		 	create_user.save()
		 	admin=temp_user['user_role']
		 	request.session.pop('temp_user',None)
		 	if not admin:
		 		return HttpResponseRedirect('/customers/viewcustomers/')
		 	else:
		 		return HttpResponseRedirect('/dashboard/viewdashboard/')

	# email = request.session.get("email")
	# if email is not None:
	# 	request.session.pop("email")

	return render(request,'otp.html')


def forgotPassword(request):
	if request.method=="POST":
		mail=request.POST.get('otp')
		User=get_user_model()
		if not User.objects.filter(email=mail).exists():
			return render(request,'forgot_password_email.html',{'error':True})
	
	return render(request,'forgot_password_email.html')





