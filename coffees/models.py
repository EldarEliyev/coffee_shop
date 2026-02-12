from django.db import models
from.categories import COFFEE_CATEGORY
from.coffee_size import COFFEE_SIZE

class Coffee(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(null=True, blank=True)
    category = models.CharField(max_length=60, choices=COFFEE_CATEGORY,  default="latte")
    image = models.ImageField(upload_to="coffee_image/", null=True, blank=True)
    has_stock = models.BooleanField(default=False)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    size_type = models.CharField(max_length=16, choices=COFFEE_SIZE,  default="small")
    discount = models.PositiveIntegerField(default=0)
    stock_count = models.PositiveIntegerField(default=0)
    rating = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
    
    def calculate_discount_price(self):
        if self.discount > 0:
            reduction = (self.price * self.discount) / 100
            return self.price - reduction
        return self.price
    
