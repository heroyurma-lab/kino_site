from django.shortcuts import render, get_object_or_404
from .models import Kino

def asosiy_sahifa(request):
    return render(request, 'asosiy.html')

def kino_list(request):
    kinolar = Kino.objects.all()
    return render(request, 'kino_list.html', {'kinolar': kinolar})

def kino_detail(request, pk):
    kino = get_object_or_404(Kino, pk=pk)
    return render(request, 'kino_detail.html', {'kino': kino})
