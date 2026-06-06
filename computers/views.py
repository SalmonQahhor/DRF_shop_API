from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticatedOrReadOnly

from .models import Category, Brand, Computer, Comment
from .serializers import (
    CategorySerializer, 
    BrandSerializer, 
    ComputerSerializer, 
    CommentSerializer
)

from .permissions import IsOwnerOrReadOnlypermission


class CategoryViewSet(viewsets.ModelViewSet):

    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class BrandViewSet(viewsets.ModelViewSet):
  
    queryset = Brand.objects.all()
    serializer_class = BrandSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class ComputerViewSet(viewsets.ModelViewSet):
    
    queryset = Computer.objects.select_related('category', 'brand', 'added_by')
    serializer_class = ComputerSerializer
    permission_classes = [IsAuthenticatedOrReadOnly, IsOwnerOrReadOnlypermission]

    def perform_create(self, serializer):
        serializer.save(added_by=self.request.user)


class CommentViewSet(viewsets.ModelViewSet):
   
    queryset = Comment.objects.select_related('user', 'computer')
    serializer_class = CommentSerializer
    permission_classes = [IsAuthenticatedOrReadOnly, IsOwnerOrReadOnlypermission]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)