from django.db import models
from users.models import User

class InventoryItem(models.Model):
	name = models.CharField(max_length=255)
	description = models.TextField()
	quantity = models.IntegerField()
	unit_price = models.DecimalField(max_digits=10, decimal_places=2)
	category = models.CharField(max_length=100)
	location = models.CharField(max_length=100)
	min_stock_level = models.IntegerField()
	added_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
	added_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

# Create your models here.
