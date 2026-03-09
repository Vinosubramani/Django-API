from django.urls import path
from .views import  employee_page,login_employee,employee_list_api
from . import views
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)


urlpatterns = [
    path('', employee_page), 
    path('api/employees/', views.employee_list),
    path('api/add-employee/', views.add_employee),
    path('login/', login_employee),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/employee-list/', employee_list_api, name='employee_list_api'),
    path('employees/above-average/', views.employees_above_average_salary),

]