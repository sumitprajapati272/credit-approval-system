# loans/urls.py

from django.urls import path
from .views import RegisterCustomerView, CheckLoanEligibilityView, ViewLoanDetailView, ViewCustomerLoansView

urlpatterns = [
    path('register', RegisterCustomerView.as_view(), name='register'),
    path('check-eligibility', CheckLoanEligibilityView.as_view(), name='check-eligibility'),
    path('view-loan/<int:loan_id>', ViewLoanDetailView.as_view(), name='view-loan'),
    path('view-loans/<int:customer_id>', ViewCustomerLoansView.as_view(), name='view-loans'),
]
