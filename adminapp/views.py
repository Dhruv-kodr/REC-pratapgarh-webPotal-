from django.shortcuts import render,redirect
from .models import Notify
from mainapp.models import User
from .models import Courses
from mainapp.models import Student
from .models import Department
from .models import Event

# Create your views here.

def admindash(request):
    return render(request,'admindash.html')

def addnotification(request):
    if request.method=="POST":
        title=request.POST['title']
        notification=request.POST['notification']
        noti=Notify.objects.create(title=title,notification=notification)
        noti.save()
        return redirect('shownotification')
    return render(request,'addnotification.html')

def shownotification(request):
    news=Notify.objects.all()
    return render(request,'shownotification.html',{'news':news})

def showuser(request):
    person=User.objects.all()
    return render(request,'showuser.html',{'person':person}) 

def addcourses(request):
    if request.method=="POST":
        cname=request.POST['cname']
        description=request.POST['description']
        cour=Courses.objects.create(cname=cname,description=description)
        cour.save()
        return redirect('viewcourses')
    return render(request,'addcourses.html') 

def viewcourese(request):
    viewcour=Courses.objects.all()
    return render(request,'viewcourses.html',{'viewcour':viewcour})   

def enquiries(request):
    enq=Student.objects.all()
    return render(request,'enquiries.html',{'enq':enq})

def deletenotification(request,id):
    noti=Notify.objects.filter(id=id).delete()
    return redirect('shownotification')

def deletecourse(request,id):
    cour=Courses.objects.filter(id=id).delete()
    return redirect('viewcourses')

def adddepartment(request):
    if request.method=="POST":
        deptname=request.POST['deptname']
        deptsdesc=request.POST['deptsdesc']
        deptldesc=request.POST['deptldesc']
        dept=Department.objects.create(deptname=deptname,deptsdesc=deptsdesc,deptldesc=deptldesc)
        dept.save()
        return redirect('showdepartment')
    return render(request,'adddepartment.html')

def showdepartment(request):
    ment=Department.objects.all()
    return render(request,'showdepartment.html',{'ment':ment})

def deletedepartment(request,id):
    dept=Department.objects.filter(id=id).delete()
    return redirect('showdepartment')


def addevent(request):
    if request.method=="POST":
        etitle=request.POST['etitle']
        edate=request.POST['edate']
        edesc=request.POST['edesc']
        event=Event.objects.create(etitle=etitle,edate=edate,edesc=edesc)
        event.save()
    return render(request,'addevent.html')

def showevent(request):
    event=Event.objects.all()
    return render(request,'showevent.html',{'event':event})

def deleteevent(request,id):
    events=Event.objects.filter(id=id).delete()
    return redirect('showevent')