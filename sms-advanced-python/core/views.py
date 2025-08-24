from rest_framework import viewsets, permissions, filters
from .models import ClassRoom, Subject, Teacher, Student, Enrollment, Attendance, Exam, Mark, Fee
from .serializers import (ClassRoomSerializer, SubjectSerializer, TeacherSerializer, StudentSerializer,
                          EnrollmentSerializer, AttendanceSerializer, ExamSerializer, MarkSerializer, FeeSerializer)

class DefaultPerms(permissions.IsAuthenticated):
    pass

class ClassRoomViewSet(viewsets.ModelViewSet):
    queryset = ClassRoom.objects.all()
    serializer_class = ClassRoomSerializer
    permission_classes = [DefaultPerms]
    filter_backends = [filters.SearchFilter]
    search_fields = ['name','section']

class SubjectViewSet(viewsets.ModelViewSet):
    queryset = Subject.objects.all()
    serializer_class = SubjectSerializer
    permission_classes = [DefaultPerms]
    filter_backends = [filters.SearchFilter]
    search_fields = ['name','code']

class TeacherViewSet(viewsets.ModelViewSet):
    queryset = Teacher.objects.all()
    serializer_class = TeacherSerializer
    permission_classes = [DefaultPerms]
    filter_backends = [filters.SearchFilter]
    search_fields = ['name','email']

class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    permission_classes = [DefaultPerms]
    filter_backends = [filters.SearchFilter]
    search_fields = ['name','roll_no']

class EnrollmentViewSet(viewsets.ModelViewSet):
    queryset = Enrollment.objects.all()
    serializer_class = EnrollmentSerializer
    permission_classes = [DefaultPerms]

class AttendanceViewSet(viewsets.ModelViewSet):
    queryset = Attendance.objects.all()
    serializer_class = AttendanceSerializer
    permission_classes = [DefaultPerms]
    filter_backends = [filters.SearchFilter]
    search_fields = ['student__name','student__roll_no']

class ExamViewSet(viewsets.ModelViewSet):
    queryset = Exam.objects.all()
    serializer_class = ExamSerializer
    permission_classes = [DefaultPerms]

class MarkViewSet(viewsets.ModelViewSet):
    queryset = Mark.objects.all()
    serializer_class = MarkSerializer
    permission_classes = [DefaultPerms]

class FeeViewSet(viewsets.ModelViewSet):
    queryset = Fee.objects.all()
    serializer_class = FeeSerializer
    permission_classes = [DefaultPerms]
