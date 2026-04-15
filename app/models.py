from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class Book(models.Model):
    title=models.CharField(max_length=200)
    author=models.CharField(max_length=100)
    isbn=models.CharField(max_length=20)
    available=models.BooleanField(default=True)
    
    def __str__(self):
        return self.title


class Borrow(models.Model):
    book=models.ForeignKey(Book,on_delete=models.CASCADE)
    borrower=models.CharField(max_length=200)
    borrow_date=models.DateField(auto_now_add=True)
    
class Return(models.Model):
    borrow=models.ForeignKey(Borrow,on_delete=models.CASCADE)
    return_date=models.DateField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.borrow.book.title} returned by {self.borrow.borrower}"

