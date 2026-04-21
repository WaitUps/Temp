from django.test import TestCase
from django.urls import reverse
from rest_framework import status
from restaurant.models import Menu
from restaurant.serializers import MenuSerializer

class MenuViewTest(TestCase):
    def setUp(self):
        # Add a few test instances of the Menu model
        Menu.objects.create(title="IceCream", price=80, inventory=100)
        Menu.objects.create(title="Bruschetta", price=15, inventory=50)
        Menu.objects.create(title="Pasta", price=25, inventory=30)

    def test_getall(self):
        # Retrieve all the Menu objects added for test purpose
        items = Menu.objects.all()
        # Serialize the objects
        serialized_data = MenuSerializer(items, many=True).data
        
        # Get response from the menu list URL
        # Replace 'menu-list' with the actual name of your URL path if different
        response = self.client.get('/restaurant/menu/')
        
        # Run assertions to check if serialized data equals the response
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, serialized_data)