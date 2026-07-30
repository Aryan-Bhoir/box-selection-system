from rest_framework import status
from rest_framework.test import APITestCase

from .models import Product, Box, Order, OrderItem


class RecommendationAPITest(APITestCase):

    def setUp(self):
        self.product1 = Product.objects.create(
            name="Laptop",
            length=30,
            width=20,
            height=5,
            weight=2
        )

        self.product2 = Product.objects.create(
            name="Mouse",
            length=10,
            width=5,
            height=4,
            weight=0.2
        )

        Box.objects.create(
            name="Small Box",
            internal_length=25,
            internal_width=25,
            internal_height=10,
            max_weight=5,
            cost=50
        )

        Box.objects.create(
            name="Medium Box",
            internal_length=35,
            internal_width=25,
            internal_height=10,
            max_weight=5,
            cost=80
        )

        Box.objects.create(
            name="Large Box",
            internal_length=50,
            internal_width=40,
            internal_height=20,
            max_weight=10,
            cost=120
        )

        self.order = Order.objects.create()

        OrderItem.objects.create(
            order=self.order,
            product=self.product1,
            quantity=1
        )

        OrderItem.objects.create(
            order=self.order,
            product=self.product2,
            quantity=2
        )

    def test_recommend_box(self):
        response = self.client.post(
            "/api/recommend-box/",
            {
                "order_id": self.order.id
            },
            format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(
            response.data["recommended_box"]["name"],
            "Medium Box"
        )

    def test_order_not_found(self):
        response = self.client.post(
            "/api/recommend-box/",
            {
                "order_id": 999
            },
            format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
        self.assertEqual(
            response.data["message"],
            "Order not found."
        )


    def test_no_suitable_box(self):
        Box.objects.all().delete()

        Box.objects.create(
            name="Tiny Box",
            internal_length=5,
            internal_width=5,
            internal_height=5,
            max_weight=1,
            cost=20
        )

        response = self.client.post(
            "/api/recommend-box/",
            {
                "order_id": self.order.id
            },
            format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
        self.assertEqual(
            response.data["message"],
            "No suitable box available."
        )