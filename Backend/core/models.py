from django.db import models
from django.utils import timezone

class Farmer(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20, unique=True)
    location = models.CharField(max_length=100)
    wallet_address = models.CharField(max_length=255, blank=True, null=True)

    def __str__(self):
        return self.name


class CaneDelivery(models.Model):
    farmer = models.ForeignKey(Farmer, on_delete=models.CASCADE, related_name='deliveries')
    quantity_tonnes = models.DecimalField(max_digits=10, decimal_places=2)
    delivery_date = models.DateTimeField(default=timezone.now)
    is_approved = models.BooleanField(default=False)
    blockchain_hash = models.CharField(max_length=255, blank=True, null=True)

    def __str__(self):
        return f"{self.farmer.name} - {self.quantity_tonnes}t on {self.delivery_date.date()}"
    
class SmartContractRecord(models.Model):
    contract_name = models.CharField(max_length=100)
    tx_hash = models.CharField(max_length=255)
    deployed_by = models.CharField(max_length=100)
    deployed_on = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.contract_name} - {self.tx_hash[:10]}..."
    
from django.db import models

class Shareholder(models.Model):
    name = models.CharField(max_length=100)
    address = models.CharField(max_length=255, unique=True)
    shares = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.name
class ShareTransaction(models.Model):
    shareholder = models.ForeignKey(Shareholder, on_delete=models.CASCADE)
    amount = models.PositiveIntegerField()
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.shareholder} bought {self.amount} shares"