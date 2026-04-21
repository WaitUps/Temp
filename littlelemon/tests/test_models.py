from django.test import TestCase #This class creates a temporary database specifically for testing.
from restaurant.models import Menu

# Create your tests here.
class MenuTest(TestCase):
    def test_get_item(self):
        # Adds a new instance of the Menu model
        item = Menu.objects.create(title="IceCream", price=80, inventory=100)
        
        # Compares the string representation with the anticipated value
        # Note: This assumes your Menu model has: def __str__(self): return f'{self.title} : {str(self.price)}'
        self.assertEqual(str(item), "IceCream : 80")