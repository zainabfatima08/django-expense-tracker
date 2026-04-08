from django import forms
from .models import Transaction

#=============TRANSACTION FORM ==============

class TransactionForm(forms.ModelForm):
    class Meta:
        model = Transaction
        fields = ['amount', 'category', 'description', 'date']

        widgets = {
            'date'         : forms.DateInput(attrs={'type': 'date'}),
            'amount'       : forms.NumberInput(attrs={'step': '0.01', 'class': 'form-control'}),
            'description'  : forms.TextInput(attrs={'class': 'form-control'}),
            'category'     : forms.Select(attrs={'class': 'form-control'}),
        }