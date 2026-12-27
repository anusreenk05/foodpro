from django.db import models
from django.utils import timezone
from sellerapp.models import *



# Create your models here.


# Create your models here.
class user_register(models.Model):
    Name=models.CharField(max_length=50)
    address=models.CharField(max_length=50)
    Email_Address=models.EmailField(max_length=100)
    MobileNumber=models.CharField(max_length=10)
    psw=models.CharField(max_length=30)
    Image = models.ImageField(upload_to='userreg/', null=True, blank=True) 

    
    def __str__(self):
        return self.Name
    
    
    

class Booking_tb(models.Model):
    Productname = models.CharField(max_length=50)
    Producttpri = models.CharField(max_length=50)
    Producttype = models.CharField(max_length=800)

    Quantity=models.CharField(max_length=90)
    date=models.DateField(default=timezone.now)
    user=models.ForeignKey(user_register,on_delete=models.CASCADE)
    seller=models.ForeignKey(seller_register,on_delete=models.CASCADE)
    

    food = models.ForeignKey(Menu_Details, on_delete=models.CASCADE, null=True, blank=True)

    Book = models.BooleanField(default=False)
    status = models.BooleanField(default=False)
    paystatus = models.BooleanField(default=False)
    def __str__(self):
        return self.Productname




