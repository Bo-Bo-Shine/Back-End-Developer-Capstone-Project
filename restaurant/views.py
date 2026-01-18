from django.shortcuts import render
from django.http import JsonResponse
from .models import Booking
from .forms import BookingForm
import json
from django.views.decorators.csrf import csrf_exempt

def book_view(request):
    form = BookingForm()
    return render(request, "book.html", {"form": form})

@csrf_exempt
def reservations_view(request):
    if request.method == "POST":
        data = json.loads(request.body)
        first_name = data.get("first_name")
        reservation_date = data.get("reservation_date")
        reservation_slot = data.get("reservation_slot")

        # Check duplicate booking
        if Booking.objects.filter(
            reservation_date=reservation_date, reservation_slot=reservation_slot
        ).exists():
            return JsonResponse({"error": "Slot already booked."})

        booking = Booking.objects.create(
            first_name=first_name,
            reservation_date=reservation_date,
            reservation_slot=reservation_slot,
        )
        return JsonResponse({"success": True})

    # GET all bookings
    date = request.GET.get("date")
    if date:
        bookings = Booking.objects.filter(reservation_date=date)
    else:
        bookings = Booking.objects.all()

    bookings_list = [
        {
            "first_name": b.first_name,
            "reservation_date": str(b.reservation_date),
            "reservation_slot": str(b.reservation_slot),
        }
        for b in bookings
    ]
    return JsonResponse(bookings_list, safe=False)
