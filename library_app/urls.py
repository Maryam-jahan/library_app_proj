from django.urls import path,include
from .views import BookViewSet,BorrowViewSet
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register('books/',BookViewSet,basename='book')
router.register('borrows/',BorrowViewSet,basename='borrow')

urlpatterns = [
    path('api/',include(router.urls)),
]