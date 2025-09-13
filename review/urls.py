from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import MovieViewSet, ReviewViewSet, movie_list, movie_detail

router = DefaultRouter()
router.register(r'movies', MovieViewSet, basename='movie')
router.register(r'reviews', ReviewViewSet, basename='review')

urlpatterns = [
    path('api/', include(router.urls)),
    path('', movie_list, name='movie_list'),
    path('reviews/', movie_list, name='review_list'),  
    path('movies/<int:pk>/', movie_detail, name='movie_detail'),
    
]