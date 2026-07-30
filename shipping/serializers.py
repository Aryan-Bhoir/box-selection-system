from rest_framework import serializers
from .models import Product,Box,Order,OrderItem


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = "__all__"

class BoxSerializer(serializers.ModelSerializer):
    class Meta:
        model = Box
        fields = "__all__"

class OrderItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderItem
        fields = ["product","quantity"]


class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True)

    class Meta:
        model = Order
        fields =["id","created_at","items"]

    def create(self,validated_data):
        items_data = validated_data.pop("items")

        order = Order.objects.create(**validated_data)

        for item in items_data:
            OrderItem.objects.create(
                order=order,**item

            )

        return order
    

class RecommendBoxSerializer(serializers.Serializer):
    order_id = serializers.IntegerField()


