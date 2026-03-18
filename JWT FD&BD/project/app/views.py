from django.shortcuts import render
from .models import Employees
from .serializers import EmployeeSerializer
from rest_framework import viewsets
from django.http import JsonResponse
from rest_framework_simplejwt.tokens import RefreshToken


# Employee CRUD API
class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employees.objects.all()
    serializer_class = EmployeeSerializer


# Registration Form + JWT Token
def register(request):

    if request.method == "POST":
        name = request.POST.get("emp_name")
        email = request.POST.get("emp_email")
        password = request.POST.get("emp_pass")

        employee = Employees.objects.create(
            emp_name=name,
            emp_email=email,
            emp_pass=password
        )

        # Generate JWT Token
        refresh = RefreshToken.for_user(employee)

        return JsonResponse({
            "message": "Registration Successful",
            "access": str(refresh.access_token),
            "refresh": str(refresh)
        })

    return render(request, "register.html")