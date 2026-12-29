from decimal import Decimal

from django.contrib.auth.models import User
from django.test import TestCase
from rest_framework.authtoken.models import Token
from rest_framework.test import APIClient

from .models import Booking, MenuItem
from .serializers import MenuItemSerializer


class MenuItemModelTest(TestCase):
    def test_get_item(self):
        item = MenuItem.objects.create(title='IceCream', price=Decimal('8.99'), inventory=100)
        self.assertEqual(item.get_item(), 'IceCream : 8.99')
        self.assertEqual(str(item), 'IceCream')


class BookingModelTest(TestCase):
    def test_booking_str(self):
        booking = Booking.objects.create(
            name='John', no_of_guests=4, booking_date='2026-12-31T19:00:00Z'
        )
        self.assertEqual(str(booking), 'John')


class MenuViewTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='tester', password='testpass123')
        self.token = Token.objects.create(user=self.user)
        self.client = APIClient()
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + self.token.key)
        MenuItem.objects.create(title='Greek Salad', price=Decimal('12.99'), inventory=20)
        MenuItem.objects.create(title='Pasta', price=Decimal('18.50'), inventory=15)

    def test_menu_requires_authentication(self):
        anon = APIClient()
        response = anon.get('/api/menu/')
        self.assertIn(response.status_code, (401, 403))

    def test_get_all_menu_items(self):
        response = self.client.get('/api/menu/')
        self.assertEqual(response.status_code, 200)
        items = MenuItem.objects.all()
        serializer = MenuItemSerializer(items, many=True)
        results = response.data['results'] if 'results' in response.data else response.data
        self.assertEqual(results, serializer.data)

    def test_create_menu_item(self):
        response = self.client.post(
            '/api/menu/', {'title': 'Bruschetta', 'price': '9.99', 'inventory': 30}, format='json'
        )
        self.assertEqual(response.status_code, 201)
        self.assertTrue(MenuItem.objects.filter(title='Bruschetta').exists())


class BookingViewTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='booker', password='testpass123')
        self.token = Token.objects.create(user=self.user)
        self.client = APIClient()
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + self.token.key)

    def test_create_and_list_booking(self):
        payload = {'name': 'Alice', 'no_of_guests': 2, 'booking_date': '2027-01-15T18:30:00Z'}
        response = self.client.post('/api/bookings/', payload, format='json')
        self.assertEqual(response.status_code, 201)
        response = self.client.get('/api/bookings/')
        self.assertEqual(response.status_code, 200)
        results = response.data['results'] if 'results' in response.data else response.data
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]['name'], 'Alice')

    def test_update_and_delete_booking(self):
        booking = Booking.objects.create(
            name='Bob', no_of_guests=3, booking_date='2027-02-01T20:00:00Z'
        )
        response = self.client.put(
            f'/api/bookings/{booking.id}/',
            {'name': 'Bob', 'no_of_guests': 5, 'booking_date': '2027-02-01T20:00:00Z'},
            format='json',
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Booking.objects.get(id=booking.id).no_of_guests, 5)
        response = self.client.delete(f'/api/bookings/{booking.id}/')
        self.assertEqual(response.status_code, 204)
        self.assertEqual(Booking.objects.count(), 0)


class RegistrationTest(TestCase):
    def test_registration_returns_token(self):
        client = APIClient()
        response = client.post(
            '/api/registration/',
            {'username': 'newuser', 'email': 'new@example.com', 'password': 'strongpass123'},
            format='json',
        )
        self.assertEqual(response.status_code, 201)
        self.assertIn('token', response.data)
        self.assertTrue(User.objects.filter(username='newuser').exists())
