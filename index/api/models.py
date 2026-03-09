from django.db import models

class Employee(models.Model):
    ROLE_CHOICES = (
        ('viewer', 'Viewer'),
        ('editor', 'Editor'),
    )
    empid = models.CharField(max_length=20, primary_key=True)
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    dob = models.DateField()
    gender = models.CharField(max_length=10)
    dept = models.CharField(max_length=50)
    join_date = models.DateField()
    address = models.TextField()
    resume = models.FileField(upload_to="resumes/", null=True, blank=True)
    password = models.CharField(max_length=128, blank=True, default='123456')
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='viewer')

    def __str__(self):
        return self.name
    
    @property
    def is_authenticated(self):
        return True


class Salary(models.Model):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE)
    month = models.CharField(max_length=20)
    amount = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.employee.name} - {self.month}"

