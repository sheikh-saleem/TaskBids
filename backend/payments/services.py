from dataclasses import dataclass
from decimal import Decimal
import stripe
from typing import Tuple

from django.conf import settings
from tasks.models import Task
from bids.models import Bid
from .models import Payment


@dataclass
class FeePolicy:
    fixed_fee: Decimal = Decimal('1.00')

    def compute_fee(self, amount: Decimal) -> Decimal:
        return self.fixed_fee


class StripeGateway:
    def __init__(self, api_key: str):
        stripe.api_key = api_key
        self.stripe = stripe

    def create_payment_intent(self, amount_cents: int, currency: str, metadata: dict):
        return self.stripe.PaymentIntent.create(
            amount=amount_cents,
            currency=currency,
            metadata=metadata,
            automatic_payment_methods={'enabled': True}
        )

    def construct_event(self, payload: bytes, sig_header: str, webhook_secret: str):
        return self.stripe.Webhook.construct_event(payload, sig_header, webhook_secret)


class PaymentService:
    def __init__(self, gateway: StripeGateway, fee_policy: FeePolicy):
        self.gateway = gateway
        self.fee_policy = fee_policy

    def create_intent_for_task(self, task: Task, buyer) -> Tuple[Payment, str]:
        if task.buyer_id != buyer.id:
            raise ValueError('Only the task owner can create a payment for this task')
        if task.status not in [Task.STATUS_ASSIGNED, Task.STATUS_OPEN]:
            # Allow creating intent only when assigned; but some flows might allow pre-pay
            if task.status != Task.STATUS_ASSIGNED:
                raise ValueError('Task must be assigned before payment')
        # Get accepted bid if any (optional for metadata)
        bid = task.bids.filter(status='accepted').first()

        amount = task.price or Decimal('10.00')
        fee = self.fee_policy.compute_fee(amount)
        net = amount - fee

        amount_cents = int(amount * 100)
        currency = 'usd'

        metadata = {
            'task_id': str(task.id),
            'buyer_id': str(buyer.id),
            'seller_id': str(task.seller_id) if task.seller_id else '',
        }
        if bid:
            metadata['bid_id'] = str(bid.id)

        intent = self.gateway.create_payment_intent(amount_cents, currency, metadata)

        payment = Payment.objects.create(
            task=task,
            bid=bid,
            buyer=buyer,
            seller=task.seller,
            amount_total=amount,
            fee_amount=fee,
            net_amount=net,
            currency=currency,
            stripe_payment_intent_id=intent.id,
            client_secret=intent.client_secret,
            status=intent.status if hasattr(intent, 'status') else Payment.STATUS_REQUIRES_PAYMENT_METHOD,
        )

        return payment, intent.client_secret

    def handle_webhook_event(self, event) -> None:
        type_ = event['type']
        data = event['data']['object']
        if type_ == 'payment_intent.succeeded':
            pi_id = data['id']
            Payment.objects.filter(stripe_payment_intent_id=pi_id).update(status=Payment.STATUS_SUCCEEDED)
            # Mark task as paid
            try:
                p = Payment.objects.get(stripe_payment_intent_id=pi_id)
                task = p.task
                task.status = Task.STATUS_PAID
                task.save(update_fields=['status'])
            except Payment.DoesNotExist:
                pass
        elif type_ == 'payment_intent.payment_failed':
            pi_id = data['id']
            Payment.objects.filter(stripe_payment_intent_id=pi_id).update(status=Payment.STATUS_FAILED)
