from django.db import models
from django.conf import settings

from apps.shares.models import Share


class Investment(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    share = models.ForeignKey(
        Share,
        on_delete=models.CASCADE
    )

    quantity = models.PositiveIntegerField()

    purchased_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.user.username} - {self.share.name}"