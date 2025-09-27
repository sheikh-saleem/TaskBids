from django.db import models
from django.conf import settings
from decimal import Decimal

from tasks.models import Task
from bids.models import Bid


class Payment(models.Model):
    STATUS_REQUIRES_PAYMENT_METHOD = 'requires_payment_method'
    STATUS_PROCESSING = 'processing'
    STATUS_SUCCEEDED = 'succeeded'
    STATUS_FAILED = 'failed'
    STATUS_CANCELED = 'canceled'

    STATUS_CHOICES = [
        (STATUS_REQUIRES_PAYMENT_METHOD, 'Requires Payment Method'),
        (STATUS_PROCESSING, 'Processing'),
        (STATUS_SUCCEEDED, 'Succeeded'),
        (STATUS_FAILED, 'Failed'),
        (STATUS_CANCELED, 'Canceled'),
    ]

    task = models.ForeignKey(Task, on_delete=models.CASCADE, related_name='payments')
    bid = models.ForeignKey(Bid, on_delete=models.SET_NULL, null=True, blank=True, related_name='payments')

    buyer = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='payments_made')
    seller = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='payments_received')

    amount_total = models.DecimalField(max_digits=8, decimal_places=2, default=Decimal('10.00'))
    fee_amount = models.DecimalField(max_digits=8, decimal_places=2, default=Decimal('1.00'))
    net_amount = models.DecimalField(max_digits=8, decimal_places=2, default=Decimal('9.00'))

    currency = models.CharField(max_length=10, default='usd')

    stripe_payment_intent_id = models.CharField(max_length=255, unique=True)
    client_secret = models.CharField(max_length=255, blank=True)

    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default=STATUS_REQUIRES_PAYMENT_METHOD)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Payment {self.stripe_payment_intent_id} ({self.status})"
