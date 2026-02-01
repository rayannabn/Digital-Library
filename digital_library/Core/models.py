from django.db import models

# Create your models here.
from django.db import models

# Create your models here.
class Book_table(models.Model):
    book_id=models.IntegerField()
    book_name=models.CharField(max_length=200)
    author=models.CharField(max_length=200)
    author_email=models.EmailField()
    price=models.DecimalField(max_digits=6, decimal_places=2)
    published_date=models.DateTimeField()
    available_stocks=models.IntegerField()

    class Meta:
        db_table='Digital Library Books'
        abstract=False    
        ordering=['-published_date','available_stocks','book_name']
        indexes=[
            models.Index(fields=['published_date']),
        ]
        verbose_name='Digi Libarary Book'
        verbose_name_plural='Digi Libarary Book'

    

