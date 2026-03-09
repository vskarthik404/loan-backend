
from rest_framework import generics
from .models import Customer, Payment
from .serializers import CustomerSerializer, PaymentSerializer


class CustomerListView(generics.ListAPIView):
    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer

class PaymentCreateView(generics.CreateAPIView):
    queryset = Payment.objects.all()
    serializer_class = PaymentSerializer

class PaymentHistoryView(generics.ListAPIView):
    serializer_class = PaymentSerializer

    def get_queryset(self):
        account_number = self.kwargs['account_number']
        return Payment.objects.filter(customer_id__account_number=account_number)