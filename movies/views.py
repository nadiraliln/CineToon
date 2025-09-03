from django.shortcuts import render, get_object_or_404
from django.utils.safestring import mark_safe
from django.core.paginator import Paginator
from .models import Movie
import markdown

def home(request):
    query = request.GET.get('q')  # search query
    movie_objects = Movie.objects.all().order_by('-id')

    if query:
        movie_objects = movie_objects.filter(title__icontains=query)

    paginator = Paginator(movie_objects, 12)  # 12 movies per page
    page_number = request.GET.get('page')
    movies = paginator.get_page(page_number)

    return render(request, 'movies/home.html', {
        'movies': movies,
        'query': query
    })

def movie_detail(request, movie_id):
    movie = get_object_or_404(Movie, id=movie_id)
    movie.description_html = mark_safe(markdown.markdown(movie.description))
    return render(request, 'movies/movie_detail.html', {'movie': movie})