from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    CategoryViewSet, ProductViewSet, SupplierViewSet,
    PurchaseViewSet, SaleViewSet,
    PaymentMethodViewSet, PaymentViewSet
)

router = DefaultRouter()
router.register(r"categories", CategoryViewSet)
router.register(r"products", ProductViewSet)
router.register(r"suppliers", SupplierViewSet)
router.register(r"purchases", PurchaseViewSet)
router.register(r"sales", SaleViewSet)
router.register(r"payment-methods", PaymentMethodViewSet)
router.register(r"payments", PaymentViewSet)

urlpatterns = [
    path("api/", include(router.urls)),
]
