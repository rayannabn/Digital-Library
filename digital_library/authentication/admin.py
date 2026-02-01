from django.contrib import admin
from .models import Student_table

# Register your models here.
from .models import Student_table
admin.site.register(Student_table)

from import_export import resources

class StudentResource(resources.ModelResource):

    class Meta:
        model=Student_table

        fields=('student_fanme','student_lname','student_email','student_fees','student_join_date')
