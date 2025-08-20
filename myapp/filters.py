import django_filters
from .models import Movie

class MovieFilter(django_filters.FilterSet):
    genre = django_filters.CharFilter(field_name='genre', lookup_expr='icontains')
    release_date = django_filters.DateFromToRangeFilter()
    rating = django_filters.RangeFilter()

    class Meta:
        model = Movie
        fields = ['genre', 'release_date', 'rating']
