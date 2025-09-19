from django.shortcuts import render,redirect,HttpResponse
from chat_app.backend import EmailOrPhoneBackend
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login,logout
from .models import *

# Create your views here.
def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == "POST":
        username=request.POST.get('username')
        password=request.POST.get('password')
        user=EmailOrPhoneBackend().authenticate(request=request,username=username,password=password)
        print(username,password)
        if user is not None:
            login(request,user)
            return redirect('home')
        
    return render(request,"login.html")


def logout_view(request):
    logout(request) 
    return redirect('home')

@login_required(login_url='login')
def home(request):
    return render(request,"home.html")

@login_required(login_url="login")
def chatlisthome(request):
    chat_list=ChatSession.objects.filter(user1=request.user)
    print("chat_list:- ",chat_list)
    return render(request,"partials/chat_list.html",{"chat_list":chat_list})


@login_required(login_url="login")
def chatlistroom(request):
    return render(request,"partials/chat_room.html")



