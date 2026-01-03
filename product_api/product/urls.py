from django.urls import path
from .views import ProductListCreateAPIView, ProductDetailAPIView

urlpatterns = [
    path('product/', ProductListCreateAPIView.as_view()),
    path('product/<int:id>/', ProductDetailAPIView.as_view()),
]
