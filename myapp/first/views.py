from django.shortcuts import render

# Create your views here.
from .models import Restaurant

def restaurant_list(request):
    data = Restaurant.objects.all()
    return render(request, 'restaurant_list.html', {'restaurants': data})