from rest_framework import serializers
from .models import Table, Menu, Order, OrderItem

class TableSerializer(serializers.ModelSerializer):
    class Meta:
        model = Table
        fields = '__all__'


class MenuSerializer(serializers.ModelSerializer):
    class Meta:
        model = Menu
        fields = '__all__'


class OrderItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderItem
        fields = ['menu', 'quantity']


class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, write_only=True)

    class Meta:
        model = Order
        fields = ['id', 'table', 'items', 'status', 'created_at']
        read_only_fields = ['id', 'status', 'created_at']

    def create(self, validated_data):
        items_data = validated_data.pop('items')
        table = validated_data['table']

        # 🚫 Prevent using occupied table
        if table.status != 'available':
            raise serializers.ValidationError("Table is not available")

        # ✅ Create order
        order = Order.objects.create(**validated_data)

        # ✅ Create order items
        for item in items_data:
            OrderItem.objects.create(order=order, **item)

        # ✅ Update table status
        table.status = 'occupied'
        table.save()

        return order
    
    

class BillItemSerializer(serializers.Serializer):
    menu_name = serializers.CharField()
    price = serializers.DecimalField(max_digits=8, decimal_places=2)
    quantity = serializers.IntegerField()
    subtotal = serializers.DecimalField(max_digits=10, decimal_places=2)


class BillSerializer(serializers.Serializer):
    table_id = serializers.IntegerField()
    table_number = serializers.IntegerField()
    items = BillItemSerializer(many=True)
    total = serializers.DecimalField(max_digits=10, decimal_places=2)
    tax = serializers.DecimalField(max_digits=6, decimal_places=2)
    grand_total = serializers.DecimalField(max_digits=10, decimal_places=2)
    
    
    



    