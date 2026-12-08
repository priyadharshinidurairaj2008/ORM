from django.shortcuts import render

# Create your views here.

from .models import CourseRegistration
from .forms import CourseRegistrationForm

def home(request):
    students = CourseRegistration.objects.all()
    print(students)
    return render(request, 'home.html', {'students': students})

def add_student(request):
    if request.method == 'POST':
        form = CourseRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = CourseRegistrationForm()

    return render(request, 'add_student.html', {'form': form})