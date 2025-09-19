from django.urls import path
from .views import *

urlpatterns = [
    path('home/',home,name="home"),
    path('',login_view,name="login"),
    path('logout/',logout_view,name="logout_view"),

    ### chats
    path('chat/list/',chatlisthome,name="chat_list_home"),
    path('chat/room/',chatlistroom,name="chat_room"),
]
