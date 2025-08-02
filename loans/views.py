from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Customer, Loan
from .serializers import CustomerSerializer, LoanSerializer
from django.shortcuts import get_object_or_404
import math

# /register
class RegisterCustomerView(APIView):
    def post(self, request):
        serializer = CustomerSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# /check-eligibility (also acts like create-loan)
class CheckLoanEligibilityView(APIView):
    def post(self, request):
        customer_id = request.data.get("customer_id")
        loan_amount = request.data.get("loan_amount")
        interest_rate = request.data.get("interest_rate")
        tenure = request.data.get("tenure")

        customer = get_object_or_404(Customer, pk=customer_id)

        if customer.monthly_salary * 36 < loan_amount:
            return Response({
                "loan_id": None,
                "customer_id": customer_id,
                "loan_approved": False,
                "message": "Loan amount exceeds eligibility.",
                "monthly_installment": 0
            })

        # Calculate EMI
        rate = interest_rate / (12 * 100)
        emi = (loan_amount * rate * (1 + rate)**tenure) / ((1 + rate)**tenure - 1)

        loan = Loan.objects.create(
            customer=customer,
            loan_amount=loan_amount,
            interest_rate=interest_rate,
            corrected_interest_rate=interest_rate,
            tenure=tenure,
            monthly_installment=round(emi, 2),
            approval=True
        )

        return Response({
            "loan_id": loan.id,
            "customer_id": customer_id,
            "loan_approved": True,
            "message": "Loan approved",
            "monthly_installment": round(emi, 2)
        })

# /view-loan/<loan_id>
class ViewLoanDetailView(APIView):
    def get(self, request, loan_id):
        loan = get_object_or_404(Loan, pk=loan_id)
        customer = loan.customer

        return Response({
            "loan_id": loan.id,
            "customer": {
                "id": customer.id,
                "first_name": customer.first_name,
                "last_name": customer.last_name,
                "phone_number": customer.phone_number,
                "age": customer.age,
            },
            "loan_amount": loan.loan_amount,
            "interest_rate": loan.interest_rate,
            "monthly_installment": loan.monthly_installment,
            "tenure": loan.tenure
        })

# /view-loans/<customer_id>
class ViewCustomerLoansView(APIView):
    def get(self, request, customer_id):
        loans = Loan.objects.filter(customer_id=customer_id)
        response_data = []
        for loan in loans:
            emi_left = loan.tenure  # assume no repayment yet
            response_data.append({
                "loan_id": loan.id,
                "loan_amount": loan.loan_amount,
                "interest_rate": loan.interest_rate,
                "monthly_installment": loan.monthly_installment,
                "repayments_left": emi_left
            })

        return Response(response_data)
