from django.urls import path
from . import views


urlpatterns = [
    path("",views.home,name="home"),
    path("rooms/",views.rooms,name="rooms"),
    path("room/<int:id>/",views.room_details,name="room_details"),
    path("book/<int:id>/",views.book_room,name="book"),
    path("payment/",views.payment,name="payment"),
    path("success/",views.success,name="success"),
    path("dashboard/",views.dashboard,name="dashboard"),
    path("register/", views.register, name="register"),
    path("login/",views.user_login,name="login"),
    path("logout/",views.user_logout,name="logout"),

]