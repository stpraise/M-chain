from django.db import models
from django.conf import settings


class Share(models.Model):
    name = models.CharField(max_length=100)

    total_shares = models.PositiveIntegerField()

    available_shares = models.PositiveIntegerField()

    price_per_share = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Investment(models.Model):
    investor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="investments"
    )

    share = models.ForeignKey(
        Share,
        on_delete=models.CASCADE,
        related_name="investments"
    )

    quantity = models.PositiveIntegerField()

    total_amount = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    purchased_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.investor.username} - {self.share.name}"
