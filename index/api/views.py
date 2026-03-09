from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Employee
from .serializers import EmployeeSerializer
from rest_framework import status
from .models import Salary
from .serializers import LoginSerializer
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import api_view, permission_classes
from rest_framework_simplejwt.tokens import RefreshToken
from .permissions import IsViewerOrEditor
from django.db import connection
from django.db.models import Avg
from django.db.models import Q
from django.views.decorators.clickjacking import xframe_options_exempt

@xframe_options_exempt
def employee_page(request):
    return render(request, "index.html")



@api_view(['GET'])
def employee_list(request):
    #stored procedure
    with connection.cursor() as cursor:
        cursor.callproc('GetEmployees')
        columns = [col[0] for col in cursor.description]
        rows=cursor.fetchall()

    data = []
    for row in rows:
        data.append(dict(zip(columns, row)))

    return Response(data)


@api_view(['POST'])
@permission_classes([IsAuthenticated,  IsViewerOrEditor])
def add_employee(request):
    serializer = EmployeeSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
def login_employee(request):
    serializer = LoginSerializer(data=request.data)

    if serializer.is_valid():
        email = serializer.validated_data['email']
        password = serializer.validated_data['password']

        try:
            employee = Employee.objects.get(email=email, password=password)
        except Employee.DoesNotExist:
            return Response({"error": "Invalid credentials"}, status=401)

    
        refresh = RefreshToken()
        refresh['empid'] = employee.empid
        refresh['name'] = employee.name
        refresh['role'] = employee.role 

        access = refresh.access_token
        

        return Response({
            "message": "Login successful",
            "empid": employee.empid,
            "name": employee.name,
            "refresh": str(refresh),
            "access": str(access)
        })

    return Response(serializer.errors, status=400)


@api_view(['GET'])
def employee_list_api(request):
    page = int(request.GET.get('page', 1))
    page_size = int(request.GET.get('page_size', 10))

    start = (page - 1) * page_size
    end = start + page_size

    employees = Employee.objects.all()

    
    search = request.GET.get('search')
    if search:
        employees = employees.filter(
            Q(empid__icontains=search) |
            Q(name__icontains=search) |
            Q(phone__icontains=search) |
            Q(email__icontains=search) |
            Q(dept__icontains=search)
        )

    total = employees.count()

    employees = employees.order_by('empid')[start:end]
    
    print(employees.query)   

    serializer = EmployeeSerializer(employees, many=True)

    return Response({
        "data": serializer.data,
        "total": total,
        "page": page,
        "page_size": page_size
    })

@api_view(['GET'])
def employees_above_average_salary(request):
    #subquery
    avg_salary = Salary.objects.aggregate(avg_salary=Avg('amount'))['avg_salary']

    salaries = Salary.objects.filter(amount__gt=avg_salary)

    data = []

    for sal in salaries:
        data.append({
            "empid": sal.employee.empid,
            "name": sal.employee.name,
            "salary": sal.amount
        })

    return Response({
        "average_salary": avg_salary,
        "employees": data
    })


