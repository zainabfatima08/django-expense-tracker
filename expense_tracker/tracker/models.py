from django.db import models
from django.utils import timezone

#=================CATEGORY MODEL=======================

class Category(models.Model):
    name      = models.CharField(max_length=50, unique=True)
    is_income = models.BooleanField(default=False)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = "Categories"

#================TRANSACTION MODEL =====================

class Transaction(models.Model):
    amount      = models.DecimalField(max_digits=12, decimal_places=2)
    category    = models.ForeignKey(Category, on_delete=models.CASCADE)
    description = models.CharField(max_length=200)
    date        = models.DateField(default=timezone.now)
    created_at  = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.category} - {self.amount} on {self.date}"

    class Meta:
        ordering = ['-date']