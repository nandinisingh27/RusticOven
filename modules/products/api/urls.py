from django.urls import path
from modules.products.api.views import *

urlpatterns = [
    path('products/', ProductListCreateView.as_view()),
    path('products/<int:pk>/', ProductDetailView.as_view()),
    path('stock/', ProductStockPollingView.as_view(), name='stock'),
    path('cart/', CartItemView.as_view(), name='cart'),
    path('checkout/', CheckoutView.as_view(), name='checkout'),
]