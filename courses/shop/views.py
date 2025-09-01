from django.shortcuts import render ,get_object_or_404
from django.http import HttpResponse
from .models import Course
from django.http import Http404


# Create your views here.
def index(request):
    courses = Course.objects.all()
    return render(request,'shop/courses.html',{'courses':courses})

def single_course(request,course_id):
    #option 1
    #try:
     #   course = Course.objects.get(pk=course_id)
      #  return render(request,'shop/single_course.html',{'course':course})
    #except Course.DoesNotExist:
     #   raise Http404("Course does not exist")
     # option 2
     course = get_object_or_404(Course,id=course_id)
     return render(request,'shop/single_course.html',{'course':course})