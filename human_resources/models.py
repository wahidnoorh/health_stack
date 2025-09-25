from django.db import models
from django.utils import timezone


class Department(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name

class Education(models.Model):
    """Ijazah/Pendidikan terakhir (misal: SMA, D3, S1, S2, dll)"""
    name = models.CharField(max_length=50, unique=True)
    description = models.TextField(blank=True, null=True)
    base_salary = models.DecimalField(max_digits=12, decimal_places=2, default=0.00)

    def __str__(self):
        return self.name

class Position(models.Model):
    title = models.CharField(max_length=100)
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name="positions")
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.title} - {self.department.name}"


class EmploymentStatus(models.Model):
    """Contoh: Permanent, Contract, Intern, Freelance"""
    name = models.CharField(max_length=50, unique=True)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name


class Employee(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100, blank=True, null=True)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20, blank=True, null=True)
    address = models.TextField(blank=True, null=True)

    position = models.ForeignKey("Position", on_delete=models.SET_NULL, null=True, related_name="employees")
    hire_date = models.DateField(default=timezone.now)
    status = models.ForeignKey("EmploymentStatus", on_delete=models.SET_NULL, null=True, related_name="employees")
    education = models.ForeignKey(Education, on_delete=models.SET_NULL, null=True, related_name="employees")

    def __str__(self):
        return f"{self.first_name} {self.last_name or ''}".strip()

    @property
    def base_salary(self):
        return self.education.base_salary if self.education else 0


class LeaveType(models.Model):
    """Contoh: Annual, Sick, Maternity, Unpaid"""
    name = models.CharField(max_length=50, unique=True)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name


class Leave(models.Model):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name="leaves")
    leave_type = models.ForeignKey(LeaveType, on_delete=models.SET_NULL, null=True, related_name="leaves")
    start_date = models.DateField()
    end_date = models.DateField()
    reason = models.TextField(blank=True, null=True)
    approved = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.employee} - {self.leave_type} ({self.start_date} → {self.end_date})"





class AllowanceType(models.Model):
    """Jenis tunjangan (misal: Transport, Makan, Kesehatan)"""
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name


class DeductionType(models.Model):
    """Jenis potongan (misal: BPJS, Pajak, Absen)"""
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name





class Payroll(models.Model):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name="payrolls")
    month = models.DateField()  # biasanya tanggal awal bulan
    allowances = models.ManyToManyField(AllowanceType, through="PayrollAllowance")
    deductions = models.ManyToManyField(DeductionType, through="PayrollDeduction")

    created_at = models.DateTimeField(auto_now_add=True)

    def total_allowances(self):
        return sum(item.amount for item in self.payrollallowance_set.all())

    def total_deductions(self):
        return sum(item.amount for item in self.payrolldeduction_set.all())

    def total_salary(self):
        return self.employee.base_salary + self.total_allowances() - self.total_deductions()

    def __str__(self):
        return f"Payroll {self.employee} - {self.month.strftime('%B %Y')}"


class PayrollAllowance(models.Model):
    payroll = models.ForeignKey(Payroll, on_delete=models.CASCADE)
    allowance_type = models.ForeignKey(AllowanceType, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=12, decimal_places=2, default=0.00)


class PayrollDeduction(models.Model):
    payroll = models.ForeignKey(Payroll, on_delete=models.CASCADE)
    deduction_type = models.ForeignKey(DeductionType, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=12, decimal_places=2, default=0.00)
