from django.db import models


class Product(models.Model):
    CATEGORIES = [
        ('hardware', 'Hardware'),
        ('software', 'Software'),
        ('accessoire', 'Accessoire'),
        ('gadget', 'Gadget'),
    ]

    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=8, decimal_places=2)
    category = models.CharField(max_length=20, choices=CATEGORIES)
    image = models.ImageField(upload_to='products/', blank=True)

    def __str__(self):
        return self.name
