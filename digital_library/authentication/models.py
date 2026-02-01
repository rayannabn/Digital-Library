from django.db import models

# Create your models here.
class Student_table(models.Model):
    student_id=models.IntegerField(primary_key=True)
    student_fanme=models.CharField(max_length=200)
    student_lname=models.CharField(max_length=200)
    student_email=models.EmailField()
    student_fees=models.DecimalField(max_digits=10, decimal_places=2)
    student_join_date=models.DateTimeField()

    class Meta:
        def __init__(self):
            pass

   
        db_table='Student'
        verbose_name='Student'
        verbose_name_plural='Students'
        indexes=[
            models.Index(fields=['student_email']),
        ]