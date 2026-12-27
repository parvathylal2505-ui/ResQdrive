from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.


class CustomUser(AbstractUser):
    usertype=models.CharField(max_length=100,null=True)

# Create your models here.
class Customer(models.Model):
    name=models.CharField(max_length=50)
    email=models.EmailField()
    phone=models.CharField(max_length=50)
    address=models.CharField(max_length=50)
    user=models.ForeignKey(CustomUser,on_delete=models.CASCADE)


class Mechanic(models.Model):
    name=models.CharField(max_length=50)
    email=models.EmailField()
    phone=models.CharField(max_length=50)
    address=models.CharField(max_length=50)
    lat = models.FloatField()
    lon = models.FloatField()
    user=models.ForeignKey(CustomUser,on_delete=models.CASCADE)


class Station(models.Model):
    
    station_name = models.CharField(max_length=150, null=True)
    email = models.EmailField()
    location = models.CharField(max_length=150, null=True)
    contact_number = models.CharField(max_length=15, null=True)
    licence_number=models.CharField(max_length=15, null=True)
    operating_hours = models.CharField(max_length=100, null=True)
    charging_types = models.CharField(max_length=200, null=True)
    price=models.CharField(max_length=50,null=True)
    image = models.FileField(upload_to='file', null=True)
    status=models.CharField(max_length=20,default='Pending')
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, null=True)


class Bookings(models.Model):
    date=models.DateTimeField(auto_now_add=True)
    mechanic=models.ForeignKey(Mechanic,on_delete=models.CASCADE,null=True)
    customer=models.ForeignKey(Customer,on_delete=models.CASCADE,null=True)
    lat=models.CharField(max_length=50)
    lon=models.CharField(max_length=50)
    estReachDist=models.CharField(max_length=100,default="-")    
    estReachTime=models.CharField(max_length=100,default="-")   
    status=models.CharField(max_length=50,default="Pending")
    rate=models.CharField(max_length=50) 
    desc=models.CharField(max_length=50) 
    review=models.BooleanField(default=False)
    
    

class SOS(models.Model):
    date=models.DateTimeField(auto_now_add=True)
    lat=models.CharField(max_length=50)
    lon=models.CharField(max_length=50)
    msg=models.CharField(max_length=150)
    customer=models.ForeignKey(Customer,on_delete=models.CASCADE,null=True)


class Fire(models.Model):
    date=models.DateTimeField(auto_now_add=True)
    lat=models.CharField(max_length=50)
    lon=models.CharField(max_length=50)
    msg=models.CharField(max_length=150)
    customer=models.ForeignKey(Customer,on_delete=models.CASCADE)


class Feedback(models.Model):
    date=models.DateTimeField(auto_now_add=True)   
    booking=models.ForeignKey(Bookings,on_delete=models.CASCADE,null=True)
    feedback=models.CharField(max_length=300,null=True,default="-")
     



class EvBooking(models.Model):
    user = models.ForeignKey(Customer, on_delete=models.CASCADE, null=True)
    station = models.ForeignKey(Station, on_delete=models.CASCADE, null=True)
    date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    status = models.CharField(max_length=20, default='Pending')


class Payment(models.Model):
    booking = models.ForeignKey(EvBooking, on_delete=models.CASCADE, null=True)
    status = models.CharField(max_length=20, default='Pending')
    date=models.DateField(auto_now_add=True)
    receipt_image = models.ImageField(upload_to='payment_receipts/', null=True, blank=True)


class EvFeedback(models.Model):
    date=models.DateTimeField(auto_now_add=True)   
    booking=models.ForeignKey(EvBooking,on_delete=models.CASCADE,null=True)
    feedback=models.CharField(max_length=300,null=True,default="-")