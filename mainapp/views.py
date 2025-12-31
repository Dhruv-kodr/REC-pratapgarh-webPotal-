from django.shortcuts import render,redirect
from mainapp import views
from .models import User
from .models import Student
from adminapp.models import Notify
from adminapp.models import Courses
from adminapp.models import Event
from adminapp.models import Department

# Create your views here.

def index(request):
    updates=Notify.objects.all()
    course=Courses.objects.all()
    events=Event.objects.all()
    depts=Department.objects.all()
    departments=Department.objects.all()
    return render(request, 'index.html',{'updates':updates,'course':course,'events':events,'depts':depts})
def about(request):
    return render(request, 'about.html')  
def contact(request):
    if request.method=="POST":
        name=request.POST['name']
        contactno=request.POST['contactno']
        email=request.POST['email']
        purpose=request.POST['purpose']
        message=request.POST['message']
        per=Student.objects.create(name=name,contactno=contactno,email=email,purpose=purpose,message=message)
        per.save()
    return render(request,'contact.html')
def register(request):
    if request.method=="POST":
        name=request.POST['name']
        contactno=request.POST['contactno']
        email=request.POST['email']
        password=request.POST['password']
        per=User.objects.create(name=name,contactno=contactno,email=email,password=password)
        per.save()
    return render(request,'register.html')  


def adminlogin(request):
    if request.method=="POST":
        email=request.POST['email']
        password=request.POST['password']
        user=User.objects.get(email=email)
        if (user and user.password==password):
            return redirect('admindash')
    return render(request,'adminlogin.html')                 

def gallery(request):
    return render(request,'gallery.html')

def computer(request):
    return render(request,'computer.html')

def civil(request):
    return render(request,'civil.html')

def mechanical(request):
    return render(request,'mechanical.html')

def electrical(request):
    return render(request,'electrical.html')