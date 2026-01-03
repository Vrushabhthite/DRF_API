from django.db import models

# Create your models here.

class Product(models.Model):
    name=models.CharField(max_length=30)
    description=models.TextField()
    price=models.CharField(max_length=10)
    imagae=models.ImageField(upload_to='products/',blank=True,null=True)
    is_active=models.BooleanField(default=True)
    created_at=models.DateTimeField(auto_now_add=True)
    update_at=models.DateTimeField(auto_now=True)


    def __str__(self):
        return self.name