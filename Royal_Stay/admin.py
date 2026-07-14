from django.contrib import admin

from .models import Room, RoomImage, Booking



# ==============================
# Room Gallery Inline
# ==============================

class RoomImageInline(admin.TabularInline):

    model = RoomImage

    extra = 3

    readonly_fields = [
        "id"
    ]





# ==============================
# Room Admin
# ==============================

@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):


    list_display = [

        "room_name",

        "room_type",

        "price",

        "available",

        "guests",

        "rating",

        "created_at",

    ]



    list_filter = [

        "room_type",

        "available",

        "wifi",

        "ac",

    ]



    search_fields = [

        "room_name",

        "room_type",

    ]



    list_editable = [

        "price",

        "available",

    ]



    inlines = [

        RoomImageInline,

    ]





# ==============================
# Booking Admin
# ==============================

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):


    list_display = [

        "user",

        "room",

        "check_in",

        "check_out",

        "guests",

        "total_amount",

        "payment_status",

        "booked_on",

    ]



    list_filter = [

        "payment_status",

        "check_in",

        "check_out",

    ]



    search_fields = [

        "user__username",

        "room__room_name",

    ]



    readonly_fields = [

        "booked_on",

    ]





# ==============================
# Room Image Admin
# ==============================

@admin.register(RoomImage)
class RoomImageAdmin(admin.ModelAdmin):


    list_display = [

        "room",

        "image",

    ]


    search_fields = [

        "room__room_name",

    ]