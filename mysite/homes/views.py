from django.shortcuts import render
from .models import Home

# Create your views here.
def home(request):
    homes = Home.objects.all()
    return render(request, 'home.html', {'homes': homes})

def home_detail(request, pk):
    home = Home.objects.get(pk=pk)
    return render(request, 'home_detail.html', {'home': home})