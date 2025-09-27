from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response

from accounts.permissions import IsBuyer, IsSeller
from tasks.models import Task
from .models import Bid
from .serializers import BidSerializer, BidCreateSerializer


class BidViewSet(viewsets.ModelViewSet):
    queryset = Bid.objects.all().order_by('-created_at')

    def get_permissions(self):
        if self.action in ['create']:
            return [permissions.IsAuthenticated(), IsSeller()]
        return [permissions.IsAuthenticated()]

    def get_serializer_class(self):
        if self.action == 'create':
            return BidCreateSerializer
        return BidSerializer

    def list(self, request, *args, **kwargs):
        user = request.user
        task_id = request.query_params.get('task')
        qs = self.queryset
        if user.role == 'seller':
            qs = qs.filter(seller=user)
        else:
            # Buyer sees bids on their tasks (optionally filter by task)
            my_task_ids = Task.objects.filter(buyer=user).values_list('id', flat=True)
            qs = qs.filter(task_id__in=my_task_ids)
            if task_id:
                qs = qs.filter(task_id=task_id)
        ser = BidSerializer(qs, many=True)
        return Response(ser.data)

    @action(detail=True, methods=['post'])
    def accept(self, request, pk=None):
        bid = self.get_object()
        task = bid.task
        if task.buyer_id != request.user.id:
            return Response({'detail': 'Only the buyer who created the task can accept a bid.'}, status=status.HTTP_403_FORBIDDEN)
        if task.status != Task.STATUS_OPEN:
            return Response({'detail': 'Task is not open.'}, status=status.HTTP_400_BAD_REQUEST)

        # Mark all other bids rejected, set this one accepted
        Bid.objects.filter(task=task).exclude(id=bid.id).update(status=Bid.STATUS_REJECTED)
        bid.status = Bid.STATUS_ACCEPTED
        bid.save()

        task.seller = bid.seller
        task.status = Task.STATUS_ASSIGNED
        task.save(update_fields=['seller', 'status'])

        return Response({'detail': 'Bid accepted', 'task_id': task.id, 'seller_id': bid.seller_id})
