from rest_framework.routers import DefaultRouter
from django.urls import path, include
from .views import (ClassRoomViewSet, SubjectViewSet, TeacherViewSet, StudentViewSet,
                    EnrollmentViewSet, AttendanceViewSet, ExamViewSet, MarkViewSet, FeeViewSet)

router = DefaultRouter()
router.register(r'classrooms', ClassRoomViewSet)
router.register(r'subjects', SubjectViewSet)
router.register(r'teachers', TeacherViewSet)
router.register(r'students', StudentViewSet)
router.register(r'enrollments', EnrollmentViewSet)
router.register(r'attendance', AttendanceViewSet)
router.register(r'exams', ExamViewSet)
router.register(r'marks', MarkViewSet)
router.register(r'fees', FeeViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
