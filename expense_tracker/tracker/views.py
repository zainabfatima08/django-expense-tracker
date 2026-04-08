from django.views import View
from django.shortcuts import render, redirect
from django.db.models import Sum
from django.utils import timezone
from django.contrib import messages
from .models import Transaction
from .forms import TransactionForm
import json

#================ DASHBOARD VIEW ====================

class DashboardView(View):

    def get(self, request):
        transactions = Transaction.objects.all().order_by('-date')[:10]

        total_income = Transaction.objects.filter(
            category__is_income=True
        ).aggregate(Sum('amount'))['amount__sum'] or 0

        total_expense = Transaction.objects.filter(
            category__is_income=False
        ).aggregate(Sum('amount'))['amount__sum'] or 0

        context = {
            'transactions'   : transactions,
            'total_income'   : total_income,
            'total_expense'  : total_expense,
            'balance'        : total_income - total_expense,
        }
        return render(request, 'dashboard.html', context)

#==================== ADD TRANSACTION===================

class AddTransactionView(View):
    def get(self, request):
        form = TransactionForm()
        return render(request, 'transaction_form.html', {'form': form})

    def post(self, request):
        form = TransactionForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Transaction added successfully!")
            return redirect('dashboard')
        return render(request, 'transaction_form.html', {'form': form})

#=====================MONTHLY SUMMARY=====================

class MonthlySummaryView(View):
    def get(self, request, year=None, month=None):
        if year is None or month is None:
            today = timezone.now()
            year  = today.year
            month = today.month

        transactions = Transaction.objects.filter(
            date__year=year,
            date__month=month
        )

        income_by_category = transactions.filter(category__is_income=True).values(
            'category__name'
        ).annotate(total=Sum('amount')).order_by('-total')

        expense_by_category = transactions.filter(category__is_income=False).values(
            'category__name'
        ).annotate(total=Sum('amount')).order_by('-total')

        total_income = sum(item['total'] for item in income_by_category) or 0
        total_expense = sum(item['total'] for item in expense_by_category) or 0

        income_labels = [item['category__name'] for item in income_by_category]
        income_values = [float(item['total']) for item in income_by_category]
        expense_labels = [item['category__name'] for item in expense_by_category]
        expense_values = [float(item['total']) for item in expense_by_category]

        context = {
            'year'                : year,
            'month'               : month,
            'income_by_category'  : income_by_category,
            'expense_by_category' : expense_by_category,
            'total_income'        : total_income,
            'total_expense'       : total_expense,
            'balance'             : total_income - total_expense,
            'income_labels'       : json.dumps(income_labels),
            'income_values'       : json.dumps(income_values),
            'expense_labels'      : json.dumps(expense_labels),
            'expense_values'      : json.dumps(expense_values),
        }
        return render(request, 'monthly_summary.html', context)
