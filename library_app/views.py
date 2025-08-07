from django.shortcuts import render
from .models import Book,Borrow
from .serializers import BookSerializer,BorrowSeriallizer,UserSerializer
from rest_framework import permissions,viewsets
from rest_framework.response import Response
from django.utils import timezone
from rest_framework.decorators import action
from django_filters.rest_framework import DjangoFilterBackend

class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer

    def get_permissions(self):
        
        if self.action in ['create','update','partial_update','destray']:
            return [permissions.IsAdminUser()]
        return [permissions.AllowAny()]
    

class BorrowViewSet(viewsets.ModelViewSet):
    serializer_class = BorrowSeriallizer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        Borrow.objects.filter(user=self.request.user)


    def perform_create(self, serializer):
        book = serializer.validated_date['book']

        if Borrow.objects.filter(book=book,is_returned=False).exists():
            raise serializer.ValidationError('this bookis currently lending')
        serializer.save(user=self.request.user)


        if book.validated_copies <=0:
            raise 
        serializer.ValidateError('this book is not available')

        book.avilable_copies -=1
        book.save()

        serializer.save(user=self.request.user)


class BorrowListViewSet(viewsets.ModelViewSet):

    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['is_returned']
    queryset = Borrow.objects.all()
    serializer_class = BorrowSeriallizer
    
    @action(detail=True,methods=['post'])
    def return_book(self,request,pk=None):
        borrow = self.get_object()
        if borrow.is_returned:
            return Response({'message':'this book is already returned'},status=400)
        borrow.is_returned = True
        borrow.retuen_date = timezone.now
        borrow.save()

        return Response({'messag':'book is returned successfuly'})
    
@action(detail=False,methods=['get'])
class BookListViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer

    def available(self,request):

        borrow_books = Borrow.objects.filter(is_returned=False).values_list('book_id',flat=True)
        available_books = Book.objects.exclude(id__in=borrow_books)

        serializer = self.get_serializer(available_books)
        return Response[serializer.data]
    
    @action(detail=False,methods=['get'],url_path='late_fees')
    def late_fees(self,request):
        borrows = Borrow.objects.filter(user=request.user,is_returned=True)
        penalty_per_day = 5000
        total_penalty = 0

        for b in borrows:
            if b.return_date > b.due_date:
                days_late = (b.due_date) - (b.return_date).days
                total_penalty += days_late * penalty_per_day

                return Response({
                    'total_penalty': total_penalty,
                    'cuerency':'toman'
                })

        

# Create your views here.
