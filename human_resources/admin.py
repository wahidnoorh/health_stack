from django.contrib import admin
from .models import (
    Department, Position, EmploymentStatus, LeaveType,
    Education, AllowanceType, DeductionType,
    Employee, Leave, Payroll, PayrollAllowance, PayrollDeduction
)


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ("name", "description")
    search_fields = ("name",)


@admin.register(Position)
class PositionAdmin(admin.ModelAdmin):
    list_display = ("title", "department")
    search_fields = ("title",)
    list_filter = ("department",)


@admin.register(EmploymentStatus)
class EmploymentStatusAdmin(admin.ModelAdmin):
    list_display = ("name", "description")


@admin.register(LeaveType)
class LeaveTypeAdmin(admin.ModelAdmin):
    list_display = ("name", "description")


@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ("name", "base_salary")
    search_fields = ("name",)


@admin.register(AllowanceType)
class AllowanceTypeAdmin(admin.ModelAdmin):
    list_display = ("name", "description")


@admin.register(DeductionType)
class DeductionTypeAdmin(admin.ModelAdmin):
    list_display = ("name", "description")


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ("first_name", "last_name", "email", "position", "status", "education")
    search_fields = ("first_name", "last_name", "email")
    list_filter = ("status", "position__department", "education")


@admin.register(Leave)
class LeaveAdmin(admin.ModelAdmin):
    list_display = ("employee", "leave_type", "start_date", "end_date", "approved")
    list_filter = ("leave_type", "approved")
    search_fields = ("employee__first_name", "employee__last_name")


class PayrollAllowanceInline(admin.TabularInline):
    model = PayrollAllowance
    extra = 1


class PayrollDeductionInline(admin.TabularInline):
    model = PayrollDeduction
    extra = 1


@admin.register(Payroll)
class PayrollAdmin(admin.ModelAdmin):
    list_display = ("employee", "month", "total_salary")
    list_filter = ("month",)
    inlines = [PayrollAllowanceInline, PayrollDeductionInline]


# Kalau mau, bisa daftarkan juga model through
admin.site.register(PayrollAllowance)
admin.site.register(PayrollDeduction)
