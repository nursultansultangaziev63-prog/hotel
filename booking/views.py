from datetime import datetime
from decimal import Decimal

from django.http import JsonResponse
from django.urls import reverse
from django.shortcuts import render, get_object_or_404, redirect

from rest_framework import generics

from .models import Room, Client, Booking, Service
from .serializers import RoomSerializer

CART_SESSION_KEY = "cart"


def _get_cart(request):
    cart = request.session.get(CART_SESSION_KEY)
    if not isinstance(cart, dict):
        cart = {}
        request.session[CART_SESSION_KEY] = cart
    return cart


def _save_cart(request, cart):
    request.session[CART_SESSION_KEY] = cart
    request.session.modified = True


def _build_cart_context(cart):
    room_ids = [int(room_id) for room_id in cart.keys() if str(room_id).isdigit()]
    rooms = Room.objects.filter(id__in=room_ids).select_related("hotel")
    room_map = {str(room.id): room for room in rooms}

    items = []
    total_price = Decimal("0")
    total_count = 0
    missing_ids = []

    for room_id, quantity in cart.items():
        room = room_map.get(str(room_id))
        if room is None:
            missing_ids.append(str(room_id))
            continue

        try:
            quantity = int(quantity)
        except (TypeError, ValueError):
            quantity = 1

        if quantity <= 0:
            continue

        line_total = room.price * quantity
        items.append({
            "room": room,
            "quantity": quantity,
            "line_total": line_total,
        })
        total_count += quantity
        total_price += line_total

    return {
        "items": items,
        "total_count": total_count,
        "total_price": total_price,
        "missing_ids": missing_ids,
    }


def api_room_detail(request, pk: int):
    room = get_object_or_404(Room, pk=pk)
    data = {
        "id": room.id,
        "hotel_id": room.hotel_id,
        "hotel_name": room.hotel.name if room.hotel_id else None,
        "number": room.number,
        "price": str(room.price),
        "is_available": room.is_available,
        "image": room.image.url if room.image else None,
    }
    return JsonResponse(data)


def index(request):
    rooms = Room.objects.all()
    return render(request, 'booking/index.html', {'rooms': rooms})


def room_detail(request, pk):
    room = get_object_or_404(Room, pk=pk)
    return render(request, 'booking/room_detail.html', {'room': room})


def book_room(request, pk):
    room = get_object_or_404(Room, pk=pk)

    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        check_in_str = request.POST.get('check_in')
        check_out_str = request.POST.get('check_out')
        service_ids = request.POST.getlist('services')

        client, created = Client.objects.get_or_create(
            email=email,
            defaults={'first_name': first_name, 'last_name': last_name, 'phone': phone}
        )

        try:
            check_in = datetime.strptime(check_in_str, '%Y-%m-%d').date()
            check_out = datetime.strptime(check_out_str, '%Y-%m-%d').date()
        except (ValueError, TypeError):
            return render(request, 'booking/book_room.html', {
                'room': room,
                'services': Service.objects.all(),
                'error_key': 'invalid_date_format',
            })

        booking = Booking.objects.create(
            client=client,
            room=room,
            check_in=check_in,
            check_out=check_out
        )

        if service_ids:
            services = Service.objects.filter(id__in=service_ids)
            booking.services.set(services)
        else:
            booking.total_price = booking.calculate_total_price()
            booking.save()

        cart = _get_cart(request)
        if str(room.pk) in cart:
            cart.pop(str(room.pk), None)
            _save_cart(request, cart)

        return redirect('booking_success', pk=booking.pk)

    services = Service.objects.all()
    return render(request, 'booking/book_room.html', {'room': room, 'services': services})


def booking_success(request, pk):
    booking = get_object_or_404(Booking, pk=pk)
    return render(request, 'booking/success.html', {'booking': booking})


def about(request):
    return render(request, 'booking/about.html')


def contact(request):
    if request.method == 'POST':
        return redirect('/contact/?sent=1')
    return render(request, 'booking/contact.html')


def cart_detail(request):
    cart = _get_cart(request)
    cart_context = _build_cart_context(cart)

    if cart_context["missing_ids"]:
        for room_id in cart_context["missing_ids"]:
            cart.pop(room_id, None)
        _save_cart(request, cart)
        cart_context = _build_cart_context(cart)

    return render(request, "booking/cart.html", cart_context)


def cart_add(request, pk):
    room = get_object_or_404(Room, pk=pk)

    if request.method != "POST":
        return redirect("room_detail", pk=room.pk)

    if not room.is_available:
        return redirect("room_detail", pk=room.pk)

    cart = _get_cart(request)
    room_id = str(room.pk)
    cart[room_id] = int(cart.get(room_id, 0)) + 1
    _save_cart(request, cart)

    next_url = request.POST.get("next") or request.META.get("HTTP_REFERER") or reverse("cart_detail")
    return redirect(next_url)


def cart_remove(request, pk):
    if request.method != "POST":
        return redirect("cart_detail")

    cart = _get_cart(request)
    cart.pop(str(pk), None)
    _save_cart(request, cart)

    next_url = request.POST.get("next") or request.META.get("HTTP_REFERER") or reverse("cart_detail")
    return redirect(next_url)


def cart_clear(request):
    if request.method == "POST":
        _save_cart(request, {})
    return redirect("cart_detail")


def checkout(request):
    cart = _get_cart(request)
    cart_context = _build_cart_context(cart)
    if not cart_context["items"]:
        return redirect("cart_detail")
    return render(request, "booking/checkout.html", cart_context)


def api_root(request):
    return JsonResponse({
        "status": "ok",
        "message": "API is working",
        "endpoints": [
            "/api/hotels/",
            "/api/rooms/",
            "/api/clients/",
            "/api/services/",
            "/api/bookings/",
            "/api/rooms/<id>/",
        ]
    })


class RoomListAPIView(generics.ListAPIView):
    queryset = Room.objects.all()
    serializer_class = RoomSerializer
