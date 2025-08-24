from django.contrib import admin
from .models import ClassRoom, Subject, Teacher, Student, Enrollment, Attendance, Exam, Mark, Fee

@admin.register(ClassRoom)
class ClassRoomAdmin(admin.ModelAdmin):
    list_display = ('id','name','section')

@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ('id','code','name')
    search_fields = ('code','name')

@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ('id','name','email','phone')
    search_fields = ('name','email')

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('id','roll_no','name','classroom')
    search_fields = ('roll_no','name')

@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ('id','student','subject','teacher')

@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ('id','student','date','status')
    list_filter = ('date','status')

@admin.register(Exam)
class ExamAdmin(admin.ModelAdmin):
    list_display = ('id','name','date','classroom')

@admin.register(Mark)
class MarkAdmin(admin.ModelAdmin):
    list_display = ('id','student','subject','exam','marks_obtained')

@admin.register(Fee)
class FeeAdmin(admin.ModelAdmin):
    list_display = ('id','student','amount','status','date')
