from django.db import models
from django.contrib.auth.models import User


class Room(models.Model):

    ROOM_TYPES = [
        ("Standard", "Standard"),
        ("Deluxe", "Deluxe"),
        ("Premium", "Premium"),
        ("Suite", "Suite"),
        ("Executive", "Executive"),
    ]

    room_name = models.CharField(max_length=150)
    room_type = models.CharField(max_length=30,choices=ROOM_TYPES,default="Standard")
    price = models.DecimalField(max_digits=10,decimal_places=2)
    description = models.TextField()
    image = models.ImageField(upload_to="rooms/")
    available = models.BooleanField(default=True)
    guests = models.PositiveIntegerField(default=2)
    bed = models.CharField(max_length=100,default="King Size Bed")
    room_size = models.CharField(max_length=50,default="350 sq.ft"
)

    wifi = models.BooleanField(default=True)

    ac = models.BooleanField(default=True)

    tv = models.BooleanField(default=True)

    breakfast = models.BooleanField(default=True)

    parking = models.BooleanField(default=True)

    swimming_pool = models.BooleanField(default=False)

    rating = models.DecimalField(max_digits=2,decimal_places=1,default=4.5)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.room_name


class RoomImage(models.Model):

    room = models.ForeignKey(Room,on_delete=models.CASCADE,related_name="gallery")

    image = models.ImageField(upload_to="room_gallery/")

    def __str__(self):
        return f"{self.room.room_name} Gallery"


class Booking(models.Model):

    PAYMENT_STATUS = [("Pending", "Pending"),("Paid", "Paid"),
    ]

    user = models.ForeignKey(User,on_delete=models.CASCADE)

    room = models.ForeignKey(Room,on_delete=models.CASCADE)

    check_in = models.DateField()

    check_out = models.DateField()

    guests = models.PositiveIntegerField(default=1)

    total_amount = models.DecimalField(max_digits=10,decimal_places=2,default=0)

    payment_status = models.CharField(max_length=20,choices=PAYMENT_STATUS,default="Pending")

    booked_on = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-booked_on"]

    def __str__(self):
        return f"{self.user.username} - {self.room.room_name}"