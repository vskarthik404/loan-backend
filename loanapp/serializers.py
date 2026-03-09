from rest_framework import serializers
from .models import Customer, Payment

class CustomerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Customer
        fields = '__all__'

        

class PaymentSerializer(serializers.ModelSerializer):

    account_number = serializers.CharField(write_only=True)

    class Meta:
        model = Payment
        fields = ['account_number','payment_amount','payment_date','status']

    def create(self, validated_data):

        account_number = validated_data.pop('account_number')

        customer = Customer.objects.get(account_number=account_number)

        payment = Payment.objects.create(
            customer_id=customer,
            **validated_data
        )

        return payment