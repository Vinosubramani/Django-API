from rest_framework_simplejwt.authentication import JWTAuthentication
from .models import Employee

class EmployeeJWTAuthentication(JWTAuthentication):
    def get_user(self, validated_token):
        empid = validated_token.get('empid')

        if not empid:
            return None

        try:
            return Employee.objects.get(empid=empid)
        except Employee.DoesNotExist:
            return None
