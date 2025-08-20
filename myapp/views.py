from django.shortcuts import render

# Create your views here.
from rest_framework import generics, filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import Movie
from .serializers import MovieSerializer
from .filters import MovieFilter
from .pagination import MovieLimitOffsetPagination

class MovieListView(generics.ListAPIView):
    queryset = Movie.objects.all().order_by('-rating', 'release_date')  # default ordering
    serializer_class = MovieSerializer
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_class = MovieFilter
    ordering_fields = ['release_date', 'rating']
    pagination_class = MovieLimitOffsetPagination
