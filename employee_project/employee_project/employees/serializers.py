
from rest_framework import serializers
from .models import EmployeeEntity

class EmployeeEntitySerializer(serializers.ModelSerializer):

    class Meta:
        model = EmployeeEntity
        fields = '__all__'
