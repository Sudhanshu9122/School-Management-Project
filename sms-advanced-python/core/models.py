from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class ClassRoom(models.Model):
    name = models.CharField(max_length=50)  # e.g., '10-A'
    section = models.CharField(max_length=5, blank=True)

    def __str__(self):
        return self.name

class Subject(models.Model):
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=20, unique=True)

    def __str__(self):
        return f"{self.code} - {self.name}"

class Teacher(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='teacher_profile', null=True, blank=True)
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20, blank=True)
    subjects = models.ManyToManyField(Subject, related_name='teachers', blank=True)

    def __str__(self):
        return self.name

class Student(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='student_profile', null=True, blank=True)
    name = models.CharField(max_length=100)
    roll_no = models.CharField(max_length=20, unique=True)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=20, blank=True)
    classroom = models.ForeignKey(ClassRoom, on_delete=models.SET_NULL, null=True, related_name='students')
    address = models.TextField(blank=True)
    dob = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.roll_no} - {self.name}"

class Enrollment(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='enrollments')
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='enrollments')
    teacher = models.ForeignKey(Teacher, on_delete=models.SET_NULL, null=True, related_name='enrollments')

    class Meta:
        unique_together = ('student', 'subject')

class Attendance(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='attendance')
    date = models.DateField()
    status = models.CharField(max_length=10, choices=[('P','Present'),('A','Absent')])

    class Meta:
        unique_together = ('student', 'date')

class Exam(models.Model):
    name = models.CharField(max_length=100)  # e.g., 'Term 1'
    date = models.DateField()
    classroom = models.ForeignKey(ClassRoom, on_delete=models.CASCADE, related_name='exams')

    def __str__(self):
        return f"{self.name} ({self.classroom})"

class Mark(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='marks')
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='marks')
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE, related_name='marks')
    marks_obtained = models.FloatField()

    class Meta:
        unique_together = ('student', 'subject', 'exam')

class Fee(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='fees')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=10, choices=[('PAID','PAID'),('UNPAID','UNPAID')], default='UNPAID')
    date = models.DateField(auto_now_add=True)
