from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from .models import Book, Borrow, Return
from .serializers import BookSerializer, BorrowSerializer, ReturnSerializer


# 📚 BOOK VIEWSET
class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer

    # 🔐 Only admin can modify, others can view
    def get_permissions(self):
        if self.request.method in ['POST', 'PUT', 'PATCH', 'DELETE']:
            return [IsAdminUser()]
        return [IsAuthenticated()]


# 📖 BORROW VIEWSET
class BorrowViewSet(viewsets.ModelViewSet):
    queryset = Borrow.objects.select_related('book', 'borrower').all()
    serializer_class = BorrowSerializer
    permission_classes = [IsAuthenticated]   # 🔐 Login required

    # 🔥 Automatically assign logged-in user
    def perform_create(self, serializer):
        serializer.save(borrower=self.request.user)

    # 🔥 Show only current user's borrows
    def get_queryset(self):
        return self.queryset.filter(borrower=self.request.user)


# 🔁 RETURN VIEWSET
class ReturnViewSet(viewsets.ModelViewSet):
    queryset = Return.objects.select_related('borrow__book').all()
    serializer_class = ReturnSerializer
    permission_classes = [IsAuthenticated]   # 🔐 Login required

    # 🔥 Only show returns of logged-in user
    def get_queryset(self):
        return self.queryset.filter(borrow__borrower=self.request.user)