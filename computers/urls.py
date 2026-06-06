from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views



router = DefaultRouter()
router.register(r'categories', views.CategoryViewSet, basename='category')
router.register(r'brands', views.BrandViewSet, basename='brand')
router.register(r'computers', views.ComputerViewSet, basename='computer')
router.register(r'comments', views.CommentViewSet, basename='comment')



urlpatterns = [
    path('', include(router.urls)),
]