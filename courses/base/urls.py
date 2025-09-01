from django.contrib import admin
from django.urls import path,include
from api.models import CourseResource,CategoryResource

category_resource = CategoryResource()
course_resource = CourseResource()

# /api/categories/2/ to get specific category and single category
# /api/courses/3/  single course
# /api/categories/ All categories
# /api/courses/  all courses

urlpatterns = [
    path('admin/', admin.site.urls),
    path('shop/', include('shop.urls')),
    path('api/', include(course_resource.urls)),
    path('api/', include(category_resource.urls)),

]
