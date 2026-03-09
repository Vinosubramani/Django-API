from rest_framework import serializers
from .models import Employee
from datetime import date
from .models import Salary


class SalarySerializer(serializers.ModelSerializer):
    class Meta:
        model = Salary
        fields = ['month', 'amount']

class EmployeeSerializer(serializers.ModelSerializer):
    salaries = SalarySerializer(source='salary_set',many=True, read_only=True)

    class Meta:
        model = Employee
        fields =  [
            'empid',
            'name',
            'email',
            'phone',
            'dob',
            'gender',
            'dept',
            'join_date',
            'address',
            'resume',
            'password',
            'salaries'
        ]
        extra_kwargs = {
    'password': {'write_only': True}
}


    def validate_name(self, value):
        if not value.replace(" ", "").isalpha():
            raise serializers.ValidationError("Name must contain only letters.")
        return value
    
    def validate_empid(self, value):
        if len(value) < 3:
            raise serializers.ValidationError("Employee ID too short.")
        return value
    
    def validate_phone(self, value):
        if not value.isdigit() or len(value) != 10:
            raise serializers.ValidationError("Phone must be 10 digits.")
        return value
    
    def validate_dob(self, value):
        today = date.today()
        age = today.year - value.year - (
            (today.month, today.day) < (value.month, value.day)
        )
        if age < 18:
            raise serializers.ValidationError("Employee must be at least 18 years old.")
        return value
    
    def validate_gender(self, value):
        if value not in ["Male", "Female"]:
            raise serializers.ValidationError("Invalid gender.")
        return value
    
    def validate_dept(self, value):
        if value not in ["HR", "IT", "Sales"]:
            raise serializers.ValidationError("Invalid department.")
        return value

    def validate_address(self, value):
        if len(value.strip()) < 5:
            raise serializers.ValidationError("Address too short.")
        return value

    def validate_resume(self, value):
        if value:
            if not value.name.endswith(('.pdf', '.doc', '.docx')):
                raise serializers.ValidationError("Resume must be PDF or DOC.")
        return value

class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField()




