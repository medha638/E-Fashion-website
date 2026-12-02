from django.db import models

class customerOrder(models.Model):
    pname=models.CharField(max_length=200)
    cost=models.CharField(max_length=200)
    quantity=models.CharField(max_length=200)
    totalcost=models.CharField(max_length=200)
    description=models.CharField(max_length=200)
    productid=models.CharField(max_length=200)
    filename=models.CharField(max_length=200)
    customerid=models.CharField(max_length=200)
    orderdate=models.CharField(max_length=200)
    status=models.CharField(max_length=200)
    currentstatus=models.CharField(max_length=200,default="PENDING")
    
class UserOrder(models.Model):
    tid=models.CharField(max_length=200)
    tname=models.CharField(max_length=200)
    cost=models.CharField(max_length=200)
    company=models.CharField(max_length=200)
    expirydate=models.CharField(max_length=200)
    batchnumber=models.CharField(max_length=200)
    quantity=models.CharField(max_length=200)
    username=models.CharField(max_length=200)
    orderdate=models.CharField(max_length=200)
    status=models.CharField(max_length=200)
    userloginname=models.CharField(max_length=2000,default='admin')

class productdetails(models.Model):
    pname=models.CharField(max_length=200)
    cost=models.CharField(max_length=200)
    description=models.CharField(max_length=200)
    uploaddate=models.CharField(max_length=200)
    models.ImageField(upload_to="media")
    filename=models.CharField(max_length=200)
    softdelete=models.CharField(max_length=5,default="0")
    


class RegisterData(models.Model):
    first_name = models.CharField(max_length=20)
    last_name = models.CharField(max_length=20)
    GENDER_CHOICE = (
        ('Male', 'Male'),
        ('Female', 'Female')
    )
    gender = models.CharField(max_length=10, choices=GENDER_CHOICE)
    username = models.CharField(max_length=20)
    password1 = models.CharField(max_length=20)
    password2 = models.CharField(max_length=20)
    email = models.EmailField(max_length=40)
    mobile = models.BigIntegerField()
    dob = models.CharField(max_length=2000)
    softdelete=models.CharField(max_length=2000,default="0")

class ContactData(models.Model):
    name = models.CharField(max_length=25)
    GENDER_CHOICE = (
        ('Male', 'Male'),
        ('Female', 'Female')
    )
    gender = models.CharField(max_length=10, choices=GENDER_CHOICE)
    email = models.EmailField(max_length=30)
    mobile = models.BigIntegerField()
    about = models.CharField(max_length=2000)

