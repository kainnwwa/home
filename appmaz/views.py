from django.shortcuts import render
from .models import Book, Publisher
from django.db.models import Count

def get_items(request):
    publishers = Publisher.objects.annotate(
        book_count=Count('book') 
    )
    
    return render(request,
        'first.html',
        {'publishers': publishers})