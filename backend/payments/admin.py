from django.contrib import admin
from .models import Payment


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('id', 'task', 'buyer', 'seller', 'amount_total', 'fee_amount', 'net_amount', 'status', 'created_at')
    list_filter = ('status', 'currency')
    search_fields = ('stripe_payment_intent_id',)
