from django.db import models

# Create your models here.
class seller_register(models.Model):
    Name=models.CharField(max_length=50)
    Email_Address=models.EmailField(max_length=100)
    MobileNumber=models.BigIntegerField()
    psw=models.CharField(max_length=30)

    
    def __str__(self):
        return self.Name
    

# class Menu_Details(models.Model):
#     Productname=models.CharField(max_length=50)
#     Producttpri=models.CharField(max_length=50)
#     Producttype=models.CharField(max_length=800)
#     seller=models.ForeignKey(seller_register,on_delete=models.CASCADE)

#     def __str__(self) :
#         return self.issue

from django.db import models

class Menu_Details(models.Model):
    Productname = models.CharField(max_length=50)
    Producttpri = models.CharField(max_length=50)
    Producttype = models.CharField(max_length=800)
    image = models.ImageField(upload_to='products/', null=True, blank=True)  # Keep just one
    seller = models.ForeignKey(
    seller_register,
    on_delete=models.CASCADE,
    null=True,
    blank=True
)
    def __str__(self):
        return self.Productname


        



