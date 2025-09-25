from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    DepartmentViewSet, PositionViewSet, EmploymentStatusViewSet,
    EducationViewSet, EmployeeViewSet,
    LeaveTypeViewSet, LeaveViewSet,
    AllowanceTypeViewSet, DeductionTypeViewSet,
    PayrollViewSet
)

router = DefaultRouter()
router.register(r"departments", DepartmentViewSet)
router.register(r"positions", PositionViewSet)
router.register(r"statuses", EmploymentStatusViewSet)
router.register(r"educations", EducationViewSet)
router.register(r"employees", EmployeeViewSet)
router.register(r"leave-types", LeaveTypeViewSet)
router.register(r"leaves", LeaveViewSet)
router.register(r"allowance-types", AllowanceTypeViewSet)
router.register(r"deduction-types", DeductionTypeViewSet)
router.register(r"payrolls", PayrollViewSet)

urlpatterns = [
    path("api/", include(router.urls)),
]
