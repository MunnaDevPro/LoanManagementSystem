from django.db import models




class main_settings(models.Model):
    total_members = models.IntegerField(default=0)
    total_outstanding_loan = models.FloatField(default=0.0)
    total_collection = models.FloatField(default=0.0)
    today_collection = models.FloatField(default=0.0)
    today_cash_in_hand = models.FloatField(default=0.0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return "Main Settings"


class interest_rate(models.Model):
    rate = models.FloatField()
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


class member_management(models.Model):
    
    Loan_duration_chooise = [
        (3, '3 Months'),
        (6, '6 Months'),
        (12, '1 Year'), 
    
    ]   
    
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    address = models.TextField()
    photo = models.ImageField(upload_to='member_photos/', blank=True, null=True)
    national_id = models.CharField(max_length=50, blank=True, null=True, unique=True)
    
    nominie_name = models.CharField(max_length=100, blank=True, null=True)
    nominie_relation = models.CharField(max_length=50, blank=True, null=True)
    nominie_phone = models.CharField(max_length=15, blank=True, null=True)
    nominie_national_id = models.CharField(max_length=50, blank=True, null=True)

    interest_rate = models.ForeignKey(interest_rate, on_delete=models.CASCADE, blank=True, null=True)

    loan_type = models.CharField(max_length=50, choices=[('monthly', 'Monthly'), ('weekly', 'Weekly')], blank=True, null=True)
    loan_amount = models.FloatField(default=0.0)
    loan_submit_duration_type = models.CharField(max_length=20, choices=Loan_duration_chooise, default=6, blank=True, null=True)
    loan_start_date = models.DateField(blank=True, null=True)
    loan_end_date = models.DateField(blank=True, null=True)
    
    monthly_installment = models.FloatField(default=0.0)
    weekly_installment = models.FloatField(default=0.0)
    
    total_loan = models.IntegerField(default=0)
    due_loan = models.IntegerField(default=0)
    paid_loan = models.IntegerField(default=0)
    
    total_paid = models.FloatField(default=0.0)
    total_due = models.FloatField(default=0.0)
    
    load_submit_day_message = models.CharField(max_length=20, blank=True, null=True, default='today your loan submited day')
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    is_active = models.BooleanField(default=False)
    loan_status = models.CharField(max_length=20, default='running')
    
    def __str__(self):
        return f"{self.name} - {self.phone} - {self.national_id} - {self.loan_amount}"
    
    

class collection_system(models.Model):
    member = models.ForeignKey(member_management, on_delete=models.CASCADE)
    amount_paid = models.FloatField()
    payment_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Collection for {self.member.name} on {self.payment_date} - Amount: {self.amount_paid}"


