from django.db import models
from django.contrib.auth.models import User

class Expense(models.Model):
    CATEGORY_CHOICES = [
        ('Makanan', 'Makanan'),
        ('Transportasi', 'Transportasi'),
        ('Belanja', 'Belanja'),
        ('Tagihan', 'Tagihan'),
        ('Hiburan', 'Hiburan'),
        ('Lainnya', 'Lainnya'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    description = models.TextField(blank=True)
    date = models.DateField()
    
    def __str__(self):
        return f"{self.category}: {self.amount} on {self.date}"