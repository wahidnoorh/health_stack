from django.shortcuts import render
from rest_framework import viewsets
from .models import (
    Department, Position, EmploymentStatus, Education,
    Employee, LeaveType, Leave,
    AllowanceType, DeductionType,
    Payroll
)
from .serializers import (
    DepartmentSerializer, PositionSerializer, EmploymentStatusSerializer,
    EducationSerializer, EmployeeSerializer,
    LeaveTypeSerializer, LeaveSerializer,
    AllowanceTypeSerializer, DeductionTypeSerializer,
    PayrollSerializer
)
# Create your views here.





#views api




class DepartmentViewSet(viewsets.ModelViewSet):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer


class PositionViewSet(viewsets.ModelViewSet):
    queryset = Position.objects.all()
    serializer_class = PositionSerializer


class EmploymentStatusViewSet(viewsets.ModelViewSet):
    queryset = EmploymentStatus.objects.all()
    serializer_class = EmploymentStatusSerializer


class EducationViewSet(viewsets.ModelViewSet):
    queryset = Education.objects.all()
    serializer_class = EducationSerializer


class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer


class LeaveTypeViewSet(viewsets.ModelViewSet):
    queryset = LeaveType.objects.all()
    serializer_class = LeaveTypeSerializer


class LeaveViewSet(viewsets.ModelViewSet):
    queryset = Leave.objects.all()
    serializer_class = LeaveSerializer


class AllowanceTypeViewSet(viewsets.ModelViewSet):
    queryset = AllowanceType.objects.all()
    serializer_class = AllowanceTypeSerializer


class DeductionTypeViewSet(viewsets.ModelViewSet):
    queryset = DeductionType.objects.all()
    serializer_class = DeductionTypeSerializer


class PayrollViewSet(viewsets.ModelViewSet):
    queryset = Payroll.objects.all()
    serializer_class = PayrollSerializer

