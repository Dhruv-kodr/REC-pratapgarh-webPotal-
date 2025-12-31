from django.db import models

# Create your models here.

class Notify(models.Model):
    title=models.CharField(max_length=100)
    notification=models.CharField(max_length=200)
    
class Courses(models.Model):
    cname=models.CharField(max_length=100)
    description=models.CharField(max_length=500)   

class Department(models.Model):
    deptname=models.CharField(max_length=100)
    deptsdesc=models.CharField(max_length=200)
    deptldesc=models.CharField(max_length=500)

class Event(models.Model):
    etitle=models.CharField(max_length=100)
    edate=models.CharField(max_length=100)
    edesc=models.CharField(max_length=200)
     