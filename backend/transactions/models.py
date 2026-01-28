from django.db import models
from users.models import User
from inventory.models import InventoryItem

class Transaction(models.Model):
	TYPE_CHOICES = [
		('receipt', 'Receipt'),
		('issue', 'Issue'),
		('audit', 'Audit'),
		('adjustment', 'Adjustment'),
	]
	type = models.CharField(max_length=20, choices=TYPE_CHOICES)
	item = models.ForeignKey(InventoryItem, on_delete=models.CASCADE)
	quantity = models.IntegerField()
	user = models.ForeignKey(User, on_delete=models.CASCADE)
	reference_id = models.IntegerField(null=True, blank=True)
	notes = models.TextField(blank=True)
	before_quantity = models.IntegerField()
	after_quantity = models.IntegerField()
	timestamp = models.DateTimeField(auto_now_add=True)

# Create your models here.
