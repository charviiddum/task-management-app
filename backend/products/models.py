#backend>products>models.py

from django.db import models
from employees.models import Employee


#different views of product
#1. name, type, progress, priority
#2. name, type, progress, priority, end date
#3. name, type, progress, leadby, start, end, priority, description, modules



class Product(models.Model):
    p_name= models.CharField(max_length=50)
    p_type= models.CharField(max_length=100, blank=True, null=True)
    p_description= models.TextField(blank=True,null=True)
    start_date= models.DateField()
    end_date= models.DateField()
    priority= models.CharField(choices=[('Low','Low'),('Medium','Medium'),('High','High')], default='Medium') #('db value', 'human readable label')
    progress= models.DecimalField(max_digits=5, decimal_places=2, default=0)
    lead= models.ForeignKey(Employee, on_delete=models.SET_NULL, null=True)

class Module(models.Model):
    m_name= models.CharField(max_length=100)
    m_progress= models.DecimalField(max_digits=5, decimal_places=2, default=0)
    product=models.ForeignKey(Product, related_name='modules', on_delete=models.CASCADE)

class Feature(models.Model):
    f_name= models.CharField(max_length=100)
    f_progress= models.DecimalField(max_digits=5, decimal_places=2, default=0)
    module= models.ForeignKey(Module, related_name='features', on_delete=models.CASCADE)

class Usecase(models.Model):
    u_name= models.CharField(max_length=100)
    u_progress= models.DecimalField(max_digits=5, decimal_places=2, default=0)
    feature= models.ForeignKey(Feature, related_name='usecases', on_delete=models.CASCADE)
    

