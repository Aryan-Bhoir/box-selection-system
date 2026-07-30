from rest_framework import generics,status
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Product,Box,Order
from .serializers import ProductSerializer,BoxSerializer,OrderSerializer,RecommendBoxSerializer


# Create your views here.
class ProductListCreateView(generics.ListCreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

class BoxListCreateView(generics.ListCreateAPIView):
    queryset = Box.objects.all()
    serializer_class = BoxSerializer

class OrderListCreateView(generics.ListCreateAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer



class RecommendBoxAPIView(APIView):

    def post(self,request):
        serializer = RecommendBoxSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
        
        order_id = serializer.validated_data["order_id"]

        try:
            order = Order.objects.get(id=order_id)
        except Order.DoesNotExist:
            return Response(
                {"message":"Order not found."},
                status=status.HTTP_404_NOT_FOUND
            )
        
        items = order.items.all()

        if not items.exists():
            return Response(
                {"message": "Order has no items."},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        required_length = max(item.product.length for item in items)
        required_width = max(item.product.width for item in items)
        required_height = max(item.product.height for item in items)

        total_weight = sum(
            item.product.weight * item.quantity
            for item in items
        )

        suitable_boxes = Box.objects.filter(
            internal_length__gte=required_length,
            internal_width__gte=required_width,
            internal_height__gte=required_height,
            max_weight__gte=total_weight
        ).order_by("cost")

        if not suitable_boxes.exists():
            return Response(
                {"message": "No suitable box available."},
                status=status.HTTP_404_NOT_FOUND
            )

        box = suitable_boxes.first()

        return Response({
            "recommended_box": {
                "id": box.id,
                "name": box.name,
                "cost": str(box.cost)
            }
        })
