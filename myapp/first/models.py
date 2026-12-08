from django.db import models

# Create your models here.

class CourseRegistration(models.Model):
    registration_id = models.AutoField(primary_key=True)
    student_name = models.CharField(max_length=100)
    register_number = models.CharField(max_length=20)
    email = models.EmailField()
    department = models.CharField(max_length=50)
    course_name = models.CharField(max_length=100)
    semester = models.IntegerField()

    def __str__(self):
        return self.student_name