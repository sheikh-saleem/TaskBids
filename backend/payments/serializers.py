from rest_framework import serializers
from .models import Payment


class PaymentSerializer(serializers.ModelSerializer):
    task_title = serializers.CharField(source='task.title', read_only=True)

    class Meta:
        model = Payment
        fields = [
            'id', 'task', 'task_title', 'bid', 'buyer', 'seller',
            'amount_total', 'fee_amount', 'net_amount', 'currency',
            'stripe_payment_intent_id', 'client_secret', 'status',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['buyer', 'seller', 'amount_total', 'fee_amount', 'net_amount', 'currency', 'stripe_payment_intent_id', 'client_secret', 'status']
