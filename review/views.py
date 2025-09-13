# review/views.py
from rest_framework import viewsets, filters
from rest_framework.pagination import LimitOffsetPagination
from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from django.db.models import Q

from .models import Movie, Review, Genre
from .serializers import MovieSerializer, ReviewSerializer
from .filters import ReviewFilter
from django_filters.rest_framework import DjangoFilterBackend


class ReviewViewSet(viewsets.ModelViewSet):
    """
    API endpoint for reviews.
    Supports:
      - Filtering by movie, rating_min, rating_max, reviewer (via ReviewFilter)
      - Ordering by rating or created_at (date)
      - Searching within content/reviewer
    """
    queryset = Review.objects.select_related('movie').all()
    serializer_class = ReviewSerializer

    filter_backends = (DjangoFilterBackend, filters.OrderingFilter, filters.SearchFilter)
    filterset_class = ReviewFilter
    ordering_fields = ['rating', 'created_at']
    ordering = ['-created_at']  # default newest first
    search_fields = ['content', 'reviewer']


class MovieLimitOffsetPagination(LimitOffsetPagination):
    default_limit = 10
    max_limit = 50


class MovieViewSet(viewsets.ReadOnlyModelViewSet):
    """
    API endpoint for movies.
    """
    queryset = Movie.objects.prefetch_related('genres', 'reviews').all()
    serializer_class = MovieSerializer
    pagination_class = MovieLimitOffsetPagination
    filter_backends = (filters.SearchFilter, filters.OrderingFilter)
    search_fields = ['title', 'actors']  # Search by movie title or actors
    ordering_fields = ['released_at', 'title', 'created_at']
    ordering = ['-released_at']


def movie_list(request):
    """
    Server-rendered movie list with filters, search, ordering.
    """
    qs = Movie.objects.prefetch_related('genres').all()

    # --- Search ---
    search = request.GET.get('search', '').strip()
    if search:
        qs = qs.filter(Q(title__icontains=search) | Q(actors__icontains=search))

    # --- Filter by genre ---
    genre_id = request.GET.get('genre')
    if genre_id:
        qs = qs.filter(genres__id=genre_id)

    # --- Filter by year range ---
    year_min = request.GET.get('year_min')
    if year_min:
        qs = qs.filter(released_at__year__gte=year_min)
    year_max = request.GET.get('year_max')
    if year_max:
        qs = qs.filter(released_at__year__lte=year_max)

    # --- Ordering ---
    ordering = request.GET.get('ordering')
    if ordering in ['title', '-title', 'released_at', '-released_at']:
        qs = qs.order_by(ordering)
    else:
        qs = qs.order_by('-released_at')  # default newest first

    # --- Pagination ---
    page_num = request.GET.get('page', 1)
    paginator = Paginator(qs, 5)  # 5 movies per page
    page_obj = paginator.get_page(page_num)

    return render(
        request,
        'review/movie_list.html',
        {
            'page_obj': page_obj,
            'genres': Genre.objects.all(),
            'query': request.GET,
        }
    )


def movie_detail(request, pk):
    """
    Server-rendered movie detail page with its reviews.
    """
    movie = get_object_or_404(Movie.objects.prefetch_related('reviews', 'genres'), pk=pk)
    reviews = movie.reviews.all().order_by('-created_at')  # newest first
    return render(request, 'review/movie_detail.html', {
        'movie': movie,
        'reviews': reviews
    })

