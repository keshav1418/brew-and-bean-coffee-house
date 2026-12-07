from django.test import TestCase
from django.urls import reverse

from .models import Category, MenuItem


class MenuDatabaseTests(TestCase):
    def setUp(self):
        drinks = Category.objects.create(name='drinks')
        MenuItem.objects.create(
            slug='test-latte',
            name='Test Latte',
            description='Test description',
            price='249.00',
            category=drinks,
            tags=['Iced', 'Popular'],
            dietary=['Vegan'],
            image='https://example.com/latte.jpg',
            is_popular=True,
            is_new=True,
        )

    def test_menu_api_returns_database_items(self):
        response = self.client.get(reverse('menu-list'))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['id'], 'test-latte')
        self.assertEqual(response.data[0]['category'], 'drinks')
        self.assertEqual(response.data[0]['isPopular'], True)
        self.assertEqual(response.data[0]['isNew'], True)
