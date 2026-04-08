from django.contrib import admin
from .models import Category, Transaction

#=============CATEGORY MODEL==================

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'is_income')
    list_filter = ('is_income',)
    search_fields = ('name',)

#==============TRANSACTION MODEL ===================

@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ('date', 'description', 'category', 'created_at')
    list_filter = ('date', 'category', 'category__is_income')
    search_fields = ('description', 'category__name')
    ordering = ('-date', '-created_at')



