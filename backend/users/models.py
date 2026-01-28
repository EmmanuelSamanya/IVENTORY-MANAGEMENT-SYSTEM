from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
	ROLE_CHOICES = [
		('JS_LOG', 'Super Admin'),
		('ADMIN', 'Admin Office'),
		('LOG_OFFICER', 'Log Officer'),
		('DRIVER', 'Driver'),
	]
	role = models.CharField(max_length=20, choices=ROLE_CHOICES)
	created_at = models.DateTimeField(auto_now_add=True)
	last_login = models.DateTimeField(null=True, blank=True)

# Create your models here.
