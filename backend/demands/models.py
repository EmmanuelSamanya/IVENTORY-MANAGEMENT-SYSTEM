from django.db import models
from users.models import User
from inventory.models import InventoryItem

class Demand(models.Model):
	STATUS_CHOICES = [
		('pending', 'Pending'),
		('approved', 'Approved'),
		('rejected', 'Rejected'),
		('fulfilled', 'Fulfilled'),
	]
	raised_by = models.ForeignKey(User, related_name='demands_raised', on_delete=models.CASCADE)
	item = models.ForeignKey(InventoryItem, on_delete=models.CASCADE)
	quantity_requested = models.IntegerField()
	reason = models.TextField()
	status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
	approved_by = models.ForeignKey(User, related_name='demands_approved', null=True, blank=True, on_delete=models.SET_NULL)
	assigned_driver = models.ForeignKey(User, related_name='demands_delivered', null=True, blank=True, on_delete=models.SET_NULL)
	created_at = models.DateTimeField(auto_now_add=True)
	approved_at = models.DateTimeField(null=True, blank=True)
	fulfilled_at = models.DateTimeField(null=True, blank=True)

# Create your models here.
