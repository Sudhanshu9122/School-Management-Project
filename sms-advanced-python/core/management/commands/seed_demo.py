from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from core.models import ClassRoom, Subject, Teacher, Student, Enrollment, Exam
from datetime import date

class Command(BaseCommand):
    help = 'Seed demo users and sample data'

    def handle(self, *args, **kwargs):
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
            self.stdout.write(self.style.SUCCESS('Created superuser: admin / admin123'))

        # Create demo teacher and student users
        tuser, _ = User.objects.get_or_create(username='teacher1', defaults={'email':'t1@example.com'})
        tuser.set_password('teacher123'); tuser.save()
        suser, _ = User.objects.get_or_create(username='student1', defaults={'email':'s1@example.com'})
        suser.set_password('student123'); suser.save()

        c10a, _ = ClassRoom.objects.get_or_create(name='10-A', section='A')
        math, _ = Subject.objects.get_or_create(name='Mathematics', code='MATH')
        sci, _ = Subject.objects.get_or_create(name='Science', code='SCI')

        teacher, _ = Teacher.objects.get_or_create(user=tuser, name='Anita Verma', email='t1@example.com', phone='9990001111')
        teacher.subjects.add(math, sci)

        student, _ = Student.objects.get_or_create(user=suser, name='Rahul Sharma', roll_no='10A-01', email='s1@example.com', classroom=c10a)

        Enrollment.objects.get_or_create(student=student, subject=math, teacher=teacher)
        Enrollment.objects.get_or_create(student=student, subject=sci, teacher=teacher)

        exam, _ = Exam.objects.get_or_create(name='Term 1', date=date.today(), classroom=c10a)

        self.stdout.write(self.style.SUCCESS('Seeded demo data successfully.'))
