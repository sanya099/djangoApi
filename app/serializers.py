from rest_framework import serializers
from .models import Book,Borrow,Return

class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model=Book
        fields='__all__'
    def validate_isbn(self,value):
        if len(value)<10:
            raise serializers.ValidationError("ISBN must be at least 10 characters long")
        return value
    


class BorrowSerializer(serializers.ModelSerializer):
    book_title = serializers.ReadOnlyField(source='book.title')

    class Meta:
        model = Borrow
        fields = ['id', 'book', 'book_title', 'borrower', 'borrow_date']

    def validate(self, data):
        book = data.get('book')

        if not book.available:
            raise serializers.ValidationError("Book is not available")

        return data

    def create(self, validated_data):
        book = validated_data['book']
        
        # Mark book as unavailable
        book.available = False
        book.save()

        return super().create(validated_data)
    

class ReturnSerializer(serializers.ModelSerializer):
    book_title = serializers.ReadOnlyField(source='borrow.book.title')
    borrower = serializers.ReadOnlyField(source='borrow.borrower')

    class Meta:
        model = Return
        fields = ['id', 'borrow', 'book_title', 'borrower', 'return_date']

    def validate(self, data):
        borrow = data.get('borrow')

        # Check if already returned
        if Return.objects.filter(borrow=borrow).exists():
            raise serializers.ValidationError("This book is already returned")

        return data

    def create(self, validated_data):
        borrow = validated_data['borrow']
        book = borrow.book

        # Mark book as available again
        book.available = True
        book.save()

        return super().create(validated_data)