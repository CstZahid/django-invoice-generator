from django.db import models
from decimal import Decimal

# Create your models here.
from django.db import models
from django.contrib.auth.models import User

class CompanyProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=255)
    address = models.TextField()
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    logo = models.ImageField(upload_to='company_logos/', null=True, blank=True)



class Client(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=255)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    address = models.TextField()
    def __str__(self):
        return self.name
    
class Product(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=255)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    def __str__(self):
        return self.name

    
class Invoice(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    client = models.ForeignKey(Client, on_delete=models.CASCADE)
    compnapy_profile = models.ForeignKey(CompanyProfile, on_delete=models.CASCADE, null=True, blank=True)
    invoice_number = models.CharField(max_length=20, null=True, blank=True)
    date = models.DateField()
    due_date = models.DateField(null=True, blank=True)

    def subtotal(self):
        return sum(item.total() for item in self.items.all())

    def tax(self):
        tax_rate = Decimal('0.10') 
        return self.subtotal() * tax_rate

    def total(self):
        return self.subtotal() + self.tax()

    def __str__(self):
        return f"Invoice {self.invoice_number} for {self.client.name}"
    


class InvoiceItem(models.Model):
    invoice = models.ForeignKey(Invoice, related_name='items', on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def total(self):
        return self.quantity * self.price
    

    def __str__(self):
        return f"{self.quantity} x {self.product.name} at {self.price} each"

    
    