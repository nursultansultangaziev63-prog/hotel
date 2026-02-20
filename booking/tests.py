from django.test import TestCase
from django.urls import reverse

from .models import Hotel, Room


class CartViewsTests(TestCase):
    def setUp(self):
        hotel = Hotel.objects.create(name="Test Hotel")
        self.room = Room.objects.create(
            hotel=hotel,
            number="101",
            price=100,
            is_available=True,
        )

    def test_add_room_to_cart(self):
        response = self.client.post(reverse("cart_add", args=[self.room.pk]))

        self.assertEqual(response.status_code, 302)
        self.assertEqual(self.client.session["cart"][str(self.room.pk)], 1)

    def test_remove_room_from_cart(self):
        self.client.post(reverse("cart_add", args=[self.room.pk]))
        response = self.client.post(reverse("cart_remove", args=[self.room.pk]))

        self.assertEqual(response.status_code, 302)
        self.assertNotIn(str(self.room.pk), self.client.session.get("cart", {}))

    def test_clear_cart(self):
        self.client.post(reverse("cart_add", args=[self.room.pk]))
        response = self.client.post(reverse("cart_clear"))

        self.assertEqual(response.status_code, 302)
        self.assertEqual(self.client.session.get("cart", {}), {})

    def test_checkout_redirects_when_cart_empty(self):
        response = self.client.get(reverse("checkout"))

        self.assertRedirects(response, reverse("cart_detail"))

    def test_unavailable_room_not_added_to_cart(self):
        unavailable_room = Room.objects.create(
            hotel=self.room.hotel,
            number="102",
            price=120,
            is_available=False,
        )
        response = self.client.post(reverse("cart_add", args=[unavailable_room.pk]))

        self.assertEqual(response.status_code, 302)
        self.assertNotIn(str(unavailable_room.pk), self.client.session.get("cart", {}))
