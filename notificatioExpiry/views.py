from django.core.mail import send_mail
from django.http import HttpResponse

def send_test_mails(request):
	send_mail(

			subject='thats the subject',
			message= 'hello this is test mail',
			from_email= 'hello22brothers@gmail.com',
			recipient_list=['textmail@example.com']
		)

	return HttpResponse('message sent!!')