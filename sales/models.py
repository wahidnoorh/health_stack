from django.db import models
from django.utils import timezone


class Category(models.Model):
    """Kategori barang, misalnya: Sembako, ATK, Elektronik"""
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name


class Product(models.Model):
    """Barang yang dijual di koperasi"""
    name = models.CharField(max_length=150)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name="products")
    stock = models.IntegerField(default=0)
    price = models.DecimalField(max_digits=12, decimal_places=2)  # harga jual
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name


# ---------------- SUPPLIER & PURCHASE ----------------

class Supplier(models.Model):
    """Pemasok barang ke koperasi"""
    name = models.CharField(max_length=150)
    contact = models.CharField(max_length=100, blank=True, null=True)
    address = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name


class Purchase(models.Model):
    """Pembelian barang dari supplier"""
    supplier = models.ForeignKey(Supplier, on_delete=models.PROTECT, related_name="purchases")
    created_at = models.DateTimeField(default=timezone.now)

    def total_amount(self):
        return sum(item.subtotal() for item in self.items.all())

    def __str__(self):
        return f"Purchase {self.id} - {self.supplier.name}"


class PurchaseItem(models.Model):
    """Detail barang yang dibeli dari supplier"""
    purchase = models.ForeignKey(Purchase, on_delete=models.CASCADE, related_name="items")
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField()
    cost_price = models.DecimalField(max_digits=12, decimal_places=2)  # harga beli

    def subtotal(self):
        return self.quantity * self.cost_price

    def __str__(self):
        return f"{self.product.name} x {self.quantity}"


# ---------------- SALES & PAYMENT ----------------

class Sale(models.Model):
    """Transaksi penjualan"""
    created_at = models.DateTimeField(default=timezone.now)

    def total_amount(self):
        return sum(item.subtotal() for item in self.items.all())

    def __str__(self):
        return f"Sale {self.id} - {self.created_at.date()}"


class SaleItem(models.Model):
    """Item dalam keranjang penjualan"""
    sale = models.ForeignKey(Sale, on_delete=models.CASCADE, related_name="items")
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=12, decimal_places=2)  # harga jual per unit

    def subtotal(self):
        return self.quantity * self.price

    def __str__(self):
        return f"{self.product.name} x {self.quantity}"


class PaymentMethod(models.Model):
    """Jenis metode pembayaran, fleksibel (Cash, Transfer, QRIS, dll)"""
    name = models.CharField(max_length=50, unique=True)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name


class Payment(models.Model):
    """Pembayaran untuk penjualan"""
    sale = models.ForeignKey(Sale, on_delete=models.CASCADE, related_name="payments")
    method = models.ForeignKey(PaymentMethod, on_delete=models.PROTECT, related_name="payments")
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    paid_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.method.name} - {self.amount}"
