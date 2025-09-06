from .models import Customers
from django.dispatch import receiver
from django.db.models.signals import post_save, post_delete
from django.core.mail import send_mail

@receiver(post_save , sender=Customers)
def notify_admin(sender,instance,created, **kwargs):
	if created:
		send_mail(

				subject='Customer Creation Notification',
				message= f"Customer {instance.first_name} {instance.last_name} has created by User {instance.user.full_name}",
				from_email='hello22brothers@gmail.com',
				recipient_list=['adminxyz@gmail.com']
			)