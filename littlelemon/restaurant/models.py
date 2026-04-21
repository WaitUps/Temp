from django.db import models
from django.core.validators import MaxValueValidator

# Create your models here.

# Table for Bookings
class Booking(models.Model):
    # Explicitly defining ID as a primary key (int 11 equivalent)
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=255)
    # Restriction for int(6): max value is 999,999
    no_of_guests = models.IntegerField(validators=[MaxValueValidator(999999)])
    booking_date = models.DateTimeField()

    def __str__(self):
        return f"{self.name} - {self.booking_date}"

# Table for Menu Items
class Menu(models.Model):
    # Explicitly defining ID as a primary key (int 5 equivalent)
    # Note: AutoField is typically 11 digits; MaxValueValidator enforces the 5-digit limit
    id = models.AutoField(primary_key=True, validators=[MaxValueValidator(99999)])
    title = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    # Restriction for int(5): max value is 99,999
    inventory = models.IntegerField(validators=[MaxValueValidator(99999)])

    def __str__(self):
        return f"{self.title} : {self.price}"
    
class MenuItem(models.Model):

    title = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    inventory = models.SmallIntegerField()

    def get_item(self):
        return f'{self.title} : {str(self.price)}'
