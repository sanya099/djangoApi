from django.contrib import admin
from .models import Book, Borrow, Return

admin.site.register(Book)
admin.site.register(Borrow)
admin.site.register(Return)