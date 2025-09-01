from tastypie.resources import ModelResource
from shop.models import Category, Course

# /api/categories/2/ to get specific category and single category
# /api/courses/3/  single course
# /api/categories/ All categories
# /api/courses/  all courses

class CategoryResource(ModelResource):
    # class attribute  in the class
    class Meta:
        queryset = Category.objects.all()
        resource_name = 'categories'
        allowed_methods = ['get']

class CourseResource(ModelResource):
    class Meta:
        queryset = Course.objects.all()
        resource_name = 'courses'
        allowed_methods = ['get','delete','post']