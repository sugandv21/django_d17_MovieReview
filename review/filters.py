import django_filters
from .models import Review

class ReviewFilter(django_filters.FilterSet):
    movie = django_filters.NumberFilter(field_name='movie__id', lookup_expr='exact')
    rating_min = django_filters.NumberFilter(field_name='rating', lookup_expr='gte')
    rating_max = django_filters.NumberFilter(field_name='rating', lookup_expr='lte')
    reviewer = django_filters.CharFilter(field_name='reviewer', lookup_expr='icontains')

    class Meta:
        model = Review
        # expose the filter param names you want available in the API
        fields = ['movie', 'rating_min', 'rating_max', 'reviewer']
