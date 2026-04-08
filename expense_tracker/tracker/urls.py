from django.urls import path
from .views import (DashboardView,
                    AddTransactionView,
                    MonthlySummaryView)

urlpatterns = [
    path('',          DashboardView.as_view(),           name='dashboard'),
    path('add/',      AddTransactionView.as_view(),      name='add_transaction'),
    path('summary/',  MonthlySummaryView.as_view(),      name='monthly_summary_current'),
    path('summary/<int:year>/<int:month>/', MonthlySummaryView.as_view(), name='monthly_summary'),
]