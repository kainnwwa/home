from django.shortcuts import HttpResponse, render, get_object_or_404
from .models import item
from django.db.models import Count, F, Sum

def get_items(request):
    result = (
           Item
          .objects
        .values('manufacturer')
        .aggregate(
            sum_book=Count(F('book'))
            )
    )
    return render(request, 'first.html',{'manufacturers': result})