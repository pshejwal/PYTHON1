
from django.db import models

class GymMember(models.Model):

    MEMBERSHIP_CHOICES = [
    ('With Trainer', 'With Trainer'),
    ('Without Trainer', 'Without Trainer'),
    ('With Guardian', 'With Guardian'),
]

    member_name = models.CharField(max_length=100)
    age = models.IntegerField()
    city = models.CharField(max_length=100)

    membership_type = models.CharField(
        max_length=20,
        choices=MEMBERSHIP_CHOICES
    )

    

    duration = models.CharField(max_length=20)
    contact = models.CharField(max_length=15)
    email = models.EmailField()

    monthly_fees = models.DecimalField(
        max_digits=8,
        decimal_places=2
    )

    payment_status = models.CharField(
        max_length=20,
        choices=[
            ('Paid', 'Paid'),
            ('Pending', 'Pending'),
        ],
        default='Pending'
    )

    joining_date = models.DateField()

    def __str__(self):
        return self.member_name
