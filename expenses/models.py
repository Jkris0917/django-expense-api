from django.db import models
from django.db.models import Sum

# Create your models here.
class Expense(models.Model):
    category = models.CharField(max_length=100)
    amount = models.FloatField()
    note = models.CharField(max_length=255, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    @classmethod
    def total_for_category(cls, category_name):
        result = cls.objects.filter(category__icontains=category_name).aggregate(total=Sum('amount'))
        return result['total'] or 0
    
    def __str__(self):
        return f"{self.category}: ¥{self.amount}"
    
    class Meta:
        ordering = ['-created_at']