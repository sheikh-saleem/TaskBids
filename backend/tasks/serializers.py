from rest_framework import serializers
from .models import Task


class TaskSerializer(serializers.ModelSerializer):
    buyer_username = serializers.CharField(source='buyer.username', read_only=True)
    seller_username = serializers.CharField(source='seller.username', read_only=True)

    class Meta:
        model = Task
        fields = [
            'id', 'title', 'description', 'deadline', 'price', 'status',
            'buyer', 'seller', 'buyer_username', 'seller_username',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['status', 'buyer', 'seller', 'created_at', 'updated_at']


class TaskCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = ['title', 'description', 'deadline']

    def create(self, validated_data):
        user = self.context['request'].user
        return Task.objects.create(buyer=user, **validated_data)
