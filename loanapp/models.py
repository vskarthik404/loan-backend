from django.db import models

class Customer(models.Model):
    account_number = models.CharField(max_length=50, unique=True)
    issue_date = models.DateField()
    interest_rate = models.FloatField()
    tenure = models.IntegerField()
    emi_due = models.DecimalField(max_digits=10, decimal_places=2)

class Payment(models.Model):
    customer_id = models.ForeignKey(Customer, on_delete=models.CASCADE)
    payment_date = models.DateField()
    payment_amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20)