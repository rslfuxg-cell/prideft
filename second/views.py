from django.shortcuts import render
from .models import Clothes

def shpo_view(request):
    clothes = Clothes.objects.all()
    return render(request,'shopview.html',{'clothes': clothes})
# Create your views here.
