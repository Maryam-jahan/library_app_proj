from .models import Book,Borrow
from rest_framework import serializers
from django.contrib.auth.models import User


class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = '__all__'


class BorrowSeriallizer(serializers.ModelSerializer):
    book_title = serializers.ReadOnlyField()
    class Meta:
        model = Borrow
        fields = ['id','book_title','borrow_date','is_returned']


class UserSerializer(serializers.ModelSerializer):

    class Meta:
        model = User
        fields = ['id','username']