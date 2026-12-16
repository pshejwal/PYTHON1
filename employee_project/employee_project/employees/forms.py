
from django import forms
from .models import EmployeeEntity

class EmployeeForm(forms.ModelForm):

    class Meta:
        model = EmployeeEntity
        fields = '__all__'
