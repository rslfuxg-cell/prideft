from django.shortcuts import render,redirect
from .models import Clothes
from .forms import MyUserFrom
from django.contrib.auth import login,logout,authenticate
def shop_view(request):
    clothes = Clothes.objects.all()
    return render(request,'shopview.html',{'clothes': clothes})

def registration(request):
    if request.method=="POST":
        froms= MyUserFrom(request.POST)
        if froms.is_valid():
            user = froms.save()
            login(request, user)
            return redirect('shopview')
    else:
        froms=MyUserFrom()
    return render(request,'regis.html',{'form':froms})
