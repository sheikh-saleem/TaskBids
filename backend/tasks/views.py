from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response

from accounts.permissions import IsBuyer, IsSeller
from .models import Task
from .serializers import TaskSerializer, TaskCreateSerializer


class TaskViewSet(viewsets.ModelViewSet):
    queryset = Task.objects.all().order_by('-created_at')
    serializer_class = TaskSerializer

    def get_permissions(self):
        if self.action in ['create', 'my']:
            return [permissions.IsAuthenticated(), IsBuyer()]
        return [permissions.IsAuthenticated()]

    def get_serializer_class(self):
        if self.action == 'create':
            return TaskCreateSerializer
        return TaskSerializer

    def list(self, request, *args, **kwargs):
        user = request.user
        if user.role == 'seller':
            qs = Task.objects.filter(status=Task.STATUS_OPEN).order_by('-created_at')
        else:
            qs = Task.objects.filter(buyer=user).order_by('-created_at')
        page = self.paginate_queryset(qs)
        if page is not None:
            ser = TaskSerializer(page, many=True)
            return self.get_paginated_response(ser.data)
        ser = TaskSerializer(qs, many=True)
        return Response(ser.data)

    @action(detail=False, methods=['get'])
    def my(self, request):
        qs = Task.objects.filter(buyer=request.user).order_by('-created_at')
        ser = TaskSerializer(qs, many=True)
        return Response(ser.data)
