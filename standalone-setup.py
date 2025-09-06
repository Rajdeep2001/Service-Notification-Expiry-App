import sys
import os

import django


if __name__ == "__main__":
	path_to_django_project = "~/Documents/django-practice/notificationExpiry"
	sys.path.append(path_to_django_project)

	os.environ.setdefault("DJANGO_SETTINGS_MODULE", "notificatioExpiry.settings")
	django.setup()

	print("Django was setup successfully")
