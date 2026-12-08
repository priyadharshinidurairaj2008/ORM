# Ex02 Django ORM Web Application
## Date: 08/12/2026
## Reg.no: 26018361

## AIM
To develop a Django Application to store and retrieve data from a E-Commerce Website Database for Amazon or Flipkart using Object Relational Mapping(ORM).


## ENTITY RELATIONSHIP DIAGRAM



## DESIGN STEPS

### STEP 1:
Clone the problem from GitHub

### STEP 2:
Create a new app in Django project

### STEP 3:
Enter the code for admin.py and models.py

### STEP 4:
Execute Django admin and create details for 10 books

## PROGRAM
~~~
admin.py
from django.contrib import admin
from .models import CourseRegistration
admin.site.register(CourseRegistration)

models.py
from django.db import models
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
~~~

## OUTPUT
![alt text](<courseproject/courseapp/Screenshot 2026-12-08 210507.png>)
![alt text](<courseproject/Screenshot 2026-12-08 210507.png>)
![alt text](<courseproject/Screenshot 2026-12-08 201245.png>)
![alt text](<courseproject/Screenshot 2026-12-08 210110.png>)

## RESULT
Thus the program for creating E-commerce website database using ORM hass been executed successfully
