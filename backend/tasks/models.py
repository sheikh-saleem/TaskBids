from django.conf import settings
from django.db import models
from decimal import Decimal


class Task(models.Model):
    STATUS_OPEN = 'open'
    STATUS_ASSIGNED = 'assigned'
    STATUS_PAID = 'paid'
    STATUS_COMPLETED = 'completed'

    STATUS_CHOICES = [
        (STATUS_OPEN, 'Open'),
        (STATUS_ASSIGNED, 'Assigned'),
        (STATUS_PAID, 'Paid'),
        (STATUS_COMPLETED, 'Completed'),
    ]

    buyer = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='tasks_created')
    seller = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='tasks_taken')

    title = models.CharField(max_length=200)
    description = models.TextField()
    deadline = models.DateField(null=True, blank=True)

    price = models.DecimalField(max_digits=6, decimal_places=2, default=Decimal('10.00'))

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_OPEN)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return f"{self.title} ({self.status})"
