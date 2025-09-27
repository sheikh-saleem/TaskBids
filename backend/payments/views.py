import os
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from rest_framework import permissions, status
from rest_framework.views import APIView
from rest_framework.response import Response

from accounts.permissions import IsBuyer
from tasks.models import Task
from .models import Payment
from .serializers import PaymentSerializer
from .services import StripeGateway, FeePolicy, PaymentService


class CreatePaymentIntentView(APIView):
    permission_classes = [permissions.IsAuthenticated, IsBuyer]

    def post(self, request):
        task_id = request.data.get('task_id')
        if not task_id:
            return Response({'detail': 'task_id is required'}, status=status.HTTP_400_BAD_REQUEST)
        try:
            task = Task.objects.get(id=task_id)
        except Task.DoesNotExist:
            return Response({'detail': 'Task not found'}, status=status.HTTP_404_NOT_FOUND)

        gateway = StripeGateway(api_key=os.environ.get('STRIPE_SECRET_KEY', ''))
        service = PaymentService(gateway=gateway, fee_policy=FeePolicy())
        try:
            payment, client_secret = service.create_intent_for_task(task, request.user)
        except ValueError as e:
            return Response({'detail': str(e)}, status=status.HTTP_400_BAD_REQUEST)

        return Response({'client_secret': client_secret, 'payment': PaymentSerializer(payment).data})


@method_decorator(csrf_exempt, name='dispatch')
class StripeWebhookView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        payload = request.body
        sig_header = request.META.get('HTTP_STRIPE_SIGNATURE')
        webhook_secret = os.environ.get('STRIPE_WEBHOOK_SECRET', '')

        gateway = StripeGateway(api_key=os.environ.get('STRIPE_SECRET_KEY', ''))

        try:
            event = gateway.construct_event(payload, sig_header, webhook_secret)
        except Exception as e:
            return Response({'detail': 'Invalid payload'}, status=status.HTTP_400_BAD_REQUEST)

        service = PaymentService(gateway=gateway, fee_policy=FeePolicy())
        service.handle_webhook_event(event)

        return Response({'received': True})
