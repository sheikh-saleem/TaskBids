from rest_framework import serializers
from .models import Bid


class BidSerializer(serializers.ModelSerializer):
    seller_username = serializers.CharField(source='seller.username', read_only=True)

    class Meta:
        model = Bid
        fields = ['id', 'task', 'seller', 'seller_username', 'proposal', 'status', 'created_at']
        read_only_fields = ['seller', 'status', 'created_at']


class BidCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Bid
        fields = ['task', 'proposal']

    def validate(self, attrs):
        user = self.context['request'].user
        task = attrs['task']
        if user.role != 'seller':
            raise serializers.ValidationError('Only sellers can place bids')
        if task.status != 'open':
            raise serializers.ValidationError('Cannot bid on non-open tasks')
        if task.buyer_id == user.id:
            raise serializers.ValidationError('Cannot bid on your own task')
        return attrs

    def create(self, validated_data):
        user = self.context['request'].user
        return Bid.objects.create(seller=user, **validated_data)
