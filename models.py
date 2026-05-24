from django.db import models
from django.contrib.auth.models import User

# This model represents a product in your store.
class Product(models.Model):
    CATEGORY_CHOICES = [
        ('footwear', 'Footwear'),
        ('jeans', 'Jeans'),
        ('tops', 'Tops & Kurtis'),
        ('skincare', 'Skincare'),
    ]

    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    image = models.ImageField(upload_to='product_images/')
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    description = models.TextField(blank=True, null=True)
# This str returns the product name when you print the object or see it in the Django admin.
    def __str__(self):
        return self.name

class Cart(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)          #Product model and If a product is deleted, delete all cart items that were linked to it.
    quantity = models.PositiveIntegerField(default=1)

    @property               
    def total(self):
        return self.product.price * self.quantity         #calculate total price
    

    def __str__(self):
        return f"{self.product.name} - Qty: {self.quantity}"


class Wishlist(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)

def __str__(self):
        return f"{self.user.username} - {self.product.name}"

