from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class Book(models.Model):
    title = models.CharField(max_length=100)
    author = models.CharField(max_length=100)
    category = models.CharField(max_length=200)
    publish_year = models.PositiveIntegerField()
    available_copies = models.PositiveIntegerField(default=1)


    def __str__(self):
        return {self.title} 
    
def default_due_date():
    return timezone.now() + timedelta(days=10)
class Borrow(models.Model):
    book = models.ForeignKey(Book,on_delete=models.CASCADE)
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    borrow_date = models.DateTimeField(timezone.now)
    return_date = models.DateTimeField(null=True,blank=True)
    is_returned = models.BooleanField(default=False)
    timedelta =10
    due_date = models.DateTimeField(default=default_due_date)

    def __str__(self):
        return f'{self.user.username} borrowed {self.book.title}'
    


# Create your models here.
