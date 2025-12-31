"""
URL configuration for recp project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from mainapp import views
from adminapp import views as vs

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.index,name="index"),
    path('about',views.about,name="about"),
    path('contact',views.contact,name="contact"),
    path('register',views.register,name="register"),
    path('showuser',vs.showuser,name="showuser"),
    path('adminlogin',views.adminlogin,name="adminlogin"),
    path('admindas',vs.admindash,name="admindash"),
    path('addnotification',vs.addnotification,name="addnotification"),
    path('shownotification',vs.shownotification,name="shownotification"),
    path('addcourses',vs.addcourses,name="addcourses"),
    path('viewcourese',vs.viewcourese,name="viewcourses"),
    path('enquiries',vs.enquiries,name="enquiries"),
    path('gallery',views.gallery,name="gallery"),
    path('computer',views.computer,name="computer"),
    path('civil',views.civil,name="civil"),
    path('mechanical',views.mechanical,name="mechanical"),
    path('electrical',views.electrical,name="electrical"),
    path('deletenotification/<id>',vs.deletenotification,name="deletenotification"),
    path('deletecourse/<id>',vs.deletecourse,name="deletecourse"),
    path('adddepartment',vs.adddepartment,name="adddepartment"),
    path('showdepartment',vs.showdepartment,name="showdepartment"),
    path('deletedepartment/<id>',vs.deletedepartment,name="deletedepartment"),
    path('addevent',vs.addevent,name="addevent"),
    path('showevent',vs.showevent,name="showevent"),
    path('deleteevent/<id>',vs.deleteevent,name="deleteevent")
]
