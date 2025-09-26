from django.urls import path
from .views import book_list, home

urlpatterns = [
    path('', home, name='home'),        # /api/
    path('books/', book_list, name='book-list'),  # /api/books/
]
