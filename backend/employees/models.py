# employees/models.py
from django.db import models

class Employee(models.Model):
    ROLE_CHOICES = [
        ('Team Leader', 'Team Leader'),
        ('Team Member', 'Team Member'),
    ]

    eid = models.AutoField(primary_key=True)
    e_name = models.CharField(max_length=100)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
    email = models.EmailField(unique=True)
    team = models.CharField(max_length=50, blank=True, null=True)
    joined_on = models.DateField(blank=True, null=True)
    reporting_to = models.ForeignKey(
        'self', on_delete=models.SET_NULL, blank=True, null=True
    )
    efficiency = models.DecimalField(max_digits=5, decimal_places=2, blank=True, null=True)

    def __str__(self):
        return self.e_name
