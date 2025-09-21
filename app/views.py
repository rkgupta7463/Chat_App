from django.shortcuts import render,redirect,HttpResponse
from chat_app.backend import EmailOrPhoneBackend
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login,logout
from .models import *
from django.shortcuts import get_object_or_404
from django.http import JsonResponse
from django.db.models import Q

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
def create_or_get_chat(request, user_id):
    friend = get_object_or_404(UserProfile, id=user_id)
    logged_user = request.user

    # Ensure smaller ID is always user1
    if logged_user.id < friend.id:
        user1, user2 = logged_user, friend
    else:
        user1, user2 = friend, logged_user

    chat, created = ChatSession.objects.get_or_create(
        user1=user1,
        user2=user2
    )

    return render(request, "partials/chat_list.html", {"chat": chat, "created": created})

@login_required(login_url="login")
def chatlistroom(request, chat_id):
    # Get the chat session
    chat = get_object_or_404(ChatSession, id=chat_id)

    # Ensure the user is part of the chat
    if request.user != chat.user1 and request.user != chat.user2:
        return render(request, "partials/403.html")  # or redirect to some page

    return render(request, "partials/chat_room.html", {"chat": chat})

def send_message(request, chat_id):
    chat = get_object_or_404(ChatSession, id=chat_id)
    message_text = request.POST.get("message")

    msg = UsersMessages.objects.create(
        chat=chat,
        replied_by=request.user,
        replied_to=(chat.user2 if chat.user1 == request.user else chat.user1),
        text_message=message_text
    )
    return JsonResponse({"status": "ok", "message": msg.text_message})


def search_frd(request):
    users = []
    if request.method == "POST":
        query = request.POST.get("search", "").strip()
        if query:
            users = UserProfile.objects.filter(
                Q(full_name__icontains=query) | Q(email__icontains=query) | Q(phone_number__icontains=query)
            ).exclude(id=request.user.id)
    return render(request, "partials/search_list.html", {"users": users})