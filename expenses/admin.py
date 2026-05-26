from django.contrib import admin
from .models import Expense

# Register your models here.
@admin.register(Expense)
class ExpenseAdmin(admin.ModelAdmin):
    list_display = ['id','category','amount','note','created_at']
    list_filter = ['category']
    search_fields = ['category', 'note']
    ordering = ['-created_at']