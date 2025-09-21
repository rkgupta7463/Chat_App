from django.urls import path
from .views import *

urlpatterns = [
    path('home/',home,name="home"),
    path('',login_view,name="login"),
    path('logout/',logout_view,name="logout_view"),

    ### chats
    path('chat/list/',chatlisthome,name="chat_list_home"),
    path('<int:user_id>/chat/list/',create_or_get_chat,name="chat_get_create"),
    path('chat/room/',chatlistroom,name="chat_room"),
    path('search/friends/',search_frd,name="search_frds"),
]
