from rest_framework import serializers
from .models import (
    Department, Position, EmploymentStatus, Education,
    Employee, LeaveType, Leave,
    AllowanceType, DeductionType,
    Payroll, PayrollAllowance, PayrollDeduction
)


class DepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = "__all__"


class PositionSerializer(serializers.ModelSerializer):
    department = DepartmentSerializer(read_only=True)
    department_id = serializers.PrimaryKeyRelatedField(
        queryset=Department.objects.all(), source="department", write_only=True
    )

    class Meta:
        model = Position
        fields = ["id", "title", "description", "department", "department_id"]


class EmploymentStatusSerializer(serializers.ModelSerializer):
    class Meta:
        model = EmploymentStatus
        fields = "__all__"


class EducationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Education
        fields = "__all__"


class EmployeeSerializer(serializers.ModelSerializer):
    position = PositionSerializer(read_only=True)
    position_id = serializers.PrimaryKeyRelatedField(
        queryset=Position.objects.all(), source="position", write_only=True
    )
    status = EmploymentStatusSerializer(read_only=True)
    status_id = serializers.PrimaryKeyRelatedField(
        queryset=EmploymentStatus.objects.all(), source="status", write_only=True
    )
    education = EducationSerializer(read_only=True)
    education_id = serializers.PrimaryKeyRelatedField(
        queryset=Education.objects.all(), source="education", write_only=True
    )
    base_salary = serializers.DecimalField(max_digits=12, decimal_places=2, read_only=True)

    class Meta:
        model = Employee
        fields = [
            "id", "first_name", "last_name", "email", "phone", "address",
            "position", "position_id", "status", "status_id",
            "education", "education_id", "hire_date", "base_salary"
        ]


class LeaveTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = LeaveType
        fields = "__all__"


class LeaveSerializer(serializers.ModelSerializer):
    employee = EmployeeSerializer(read_only=True)
    employee_id = serializers.PrimaryKeyRelatedField(
        queryset=Employee.objects.all(), source="employee", write_only=True
    )
    leave_type = LeaveTypeSerializer(read_only=True)
    leave_type_id = serializers.PrimaryKeyRelatedField(
        queryset=LeaveType.objects.all(), source="leave_type", write_only=True
    )

    class Meta:
        model = Leave
        fields = [
            "id", "employee", "employee_id", "leave_type", "leave_type_id",
            "start_date", "end_date", "reason", "approved"
        ]


class AllowanceTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = AllowanceType
        fields = "__all__"


class DeductionTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = DeductionType
        fields = "__all__"


class PayrollAllowanceSerializer(serializers.ModelSerializer):
    allowance_type = AllowanceTypeSerializer(read_only=True)
    allowance_type_id = serializers.PrimaryKeyRelatedField(
        queryset=AllowanceType.objects.all(), source="allowance_type", write_only=True
    )

    class Meta:
        model = PayrollAllowance
        fields = ["id", "allowance_type", "allowance_type_id", "amount"]


class PayrollDeductionSerializer(serializers.ModelSerializer):
    deduction_type = DeductionTypeSerializer(read_only=True)
    deduction_type_id = serializers.PrimaryKeyRelatedField(
        queryset=DeductionType.objects.all(), source="deduction_type", write_only=True
    )

    class Meta:
        model = PayrollDeduction
        fields = ["id", "deduction_type", "deduction_type_id", "amount"]


class PayrollSerializer(serializers.ModelSerializer):
    employee = EmployeeSerializer(read_only=True)
    employee_id = serializers.PrimaryKeyRelatedField(
        queryset=Employee.objects.all(), source="employee", write_only=True
    )
    allowances = PayrollAllowanceSerializer(many=True, source="payrollallowance_set", read_only=True)
    deductions = PayrollDeductionSerializer(many=True, source="payrolldeduction_set", read_only=True)
    total_salary = serializers.SerializerMethodField()
    final_salary = serializers.DecimalField(max_digits=12, decimal_places=2, read_only=True)

    class Meta:
        model = Payroll
        fields = [
            "id", "employee", "employee_id", "month",
            "allowances", "deductions", "total_salary",
            "final_salary", "created_at"
        ]

    def get_total_salary(self, obj):
        return obj.total_salary()

    def create(self, validated_data):
        payroll = Payroll.objects.create(**validated_data)
        # Simpan snapshot final salary
        payroll.final_salary = payroll.total_salary()
        payroll.save()
        return payroll
