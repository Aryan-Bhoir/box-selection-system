from django.urls import path
from .views import ProductListCreateView,BoxListCreateView,OrderListCreateView,RecommendBoxAPIView

urlpatterns = [
    path("products/",ProductListCreateView.as_view()),
    path("boxes/",BoxListCreateView.as_view()),
    path("orders/",OrderListCreateView.as_view()),
    path("recommend-box/",RecommendBoxAPIView.as_view()),

]