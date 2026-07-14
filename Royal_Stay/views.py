from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.forms import (UserCreationForm,AuthenticationForm)
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Room, Booking
from .forms import BookingForm

def home(request):
    rooms = Room.objects.filter(available=True).order_by("-rating")[:6]
    return render(request,"Royal_Stay/home.html",{"featured_rooms":rooms})

def rooms(request):
    rooms = Room.objects.filter(available=True)
    search = request.GET.get("q")
    room_type = request.GET.get("type")

    if search:
        rooms = rooms.filter(Q(room_name__icontains=search)
            |
        Q(room_type__icontains=search))
    if room_type:
        rooms = rooms.filter(room_type=room_type)
    return render(request,"Royal_Stay/rooms.html",{"rooms":rooms,"query":search,"room_type":room_type})
    
def room_details(request,id):
    room = get_object_or_404(Room,id=id)
    related = Room.objects.filter(room_type=room.room_type,available=True).exclude(id=id)[:4]
    return render(request,"Royal_Stay/room_details.html",{"room":room,"gallery":room.gallery.all(),"related_rooms":related})

@login_required
def book_room(request, id):
    room = get_object_or_404(Room,id=id)
    if request.method == "POST":
        form = BookingForm(request.POST)
        if form.is_valid():
            check_in = form.cleaned_data["check_in"]
            check_out = form.cleaned_data["check_out"]
            booking_exists = Booking.objects.filter(room=room,payment_status="Paid",check_in__lt=check_out,check_out__gt=check_in,).exists()

            if booking_exists:
                messages.error(request,"This room is already booked for the selected dates.")
                return redirect("room_details",id=id)
            booking = form.save(commit=False)
            booking.user = request.user
            booking.room = room
            nights = (booking.check_out -booking.check_in).days
            booking.total_amount = room.price * nights
            booking.payment_status = "Pending"
            booking.save()
            request.session["booking_id"] = booking.id
            return redirect("payment")
    else:
        form = BookingForm()
    return render(request,"Royal_Stay/booking.html",{"room": room,"form": form,})

@login_required
def payment(request):

    booking_id = request.session.get("booking_id")

    if not booking_id:
        return redirect("rooms")

    booking = get_object_or_404(Booking,id=booking_id)

    if request.method == "POST":
        booking.payment_status = "Paid"
        booking.save()
        messages.success(
            request,"Payment Successful!")
        return redirect("success")

    return render(request,"Royal_Stay/payment.html",{"booking": booking})

@login_required
def success(request):
    booking_id=request.session.get("booking_id")
    booking=Booking.objects.filter(id=booking_id).first()
    return render(request,"Royal_Stay/success.html",{"booking":booking})

@login_required
def dashboard(request):
    bookings=Booking.objects.filter(user=request.user)

    return render(request,"Royal_Stay/dashboard.html",{"bookings":bookings})


def register(request):
    if request.method == 'POST':
        form =UserCreationForm(request.POST)
        if form.is_valid():
            user=form.save()
            login(request,user)
            messages.success(request,"Account created successfully")
            return redirect('home')
        else:
            print(form.errors)
    else:
        form =UserCreationForm()

    return render(request,'Royal_Stay/register.html',{'form':form})

def user_login(request):

    if request.method=="POST":
        form=AuthenticationForm(request,data=request.POST)
        if form.is_valid():
            login(request,form.get_user())
            return redirect("home")
    else:
        form=AuthenticationForm()
    return render(request,"Royal_Stay/login.html",{"form":form})

@login_required

def user_logout(request):
    logout(request)
    return redirect("login")