from django.urls import path
from .views import (
    index, room_detail, book_room,
    booking_success, about, contact,
    cart_detail, cart_add, cart_remove, cart_clear, checkout,
    api_room_detail, RoomListAPIView,
)

urlpatterns = [
    # site
    path('', index, name='index'),
    path('rooms/<int:pk>/', room_detail, name='room_detail'),
    path('rooms/<int:pk>/book/', book_room, name='book_room'),
    path('booking/<int:pk>/success/', booking_success, name='booking_success'),
    path('about/', about, name='about'),
    path('contact/', contact, name='contact'),
    path('cart/', cart_detail, name='cart_detail'),
    path('cart/add/<int:pk>/', cart_add, name='cart_add'),
    path('cart/remove/<int:pk>/', cart_remove, name='cart_remove'),
    path('cart/clear/', cart_clear, name='cart_clear'),
    path('checkout/', checkout, name='checkout'),

    # API endpoints
    path('api/rooms/', RoomListAPIView.as_view(), name='api-rooms'),
    path('api/rooms/<int:pk>/', api_room_detail, name='api_room_detail'),
]
