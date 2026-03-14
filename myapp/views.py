from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request, 'index.html')

def course(request):
    return render(request, 'course.html')

def register(request):
    return render(request, 'register.html')