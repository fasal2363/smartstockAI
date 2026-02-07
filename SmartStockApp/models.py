from django.db import models
# Create your models here.
class LoginTable(models.Model):
    username=models.CharField(max_length=50,null=True,blank=True)
    password=models.CharField(max_length=50,null=True,blank=True)
    usertype=models.CharField(max_length=50,null=True,blank=True)

class ManufacturingCompanyTable(models.Model):
    name=models.CharField(max_length=50,null=True,blank=True)
    phone=models.BigIntegerField(null=True,blank=True)
    address=models.CharField(max_length=50,null=True,blank=True)
    image=models.FileField(upload_to="manufact_img/",null=True,blank=True)
    LOGINID=models.ForeignKey(LoginTable,on_delete=models.CASCADE,null=True,blank=True)

class ManagerTable(models.Model):
    name=models.CharField(max_length=50,null=True,blank=True)
    phone=models.BigIntegerField(null=True,blank=True)
    age=models.IntegerField(null=True,blank=True)
    gender=models.CharField(max_length=50,null=True,blank=True)
    qualification=models.CharField(max_length=50,null=True,blank=True)
    cv=models.FileField(upload_to='cv/',null=True,blank=True)
    LOGINID=models.ForeignKey(LoginTable,on_delete=models.CASCADE,null=True,blank=True)

class ProductTable(models.Model):
    MANUFACTUREID=models.ForeignKey(ManufacturingCompanyTable,on_delete=models.CASCADE,null=True,blank=True)
    productname=models.CharField(max_length=100,null=True,blank=True)
    price=models.FloatField(null=True,blank=True)
    quantity=models.FloatField(null=True,blank=True)
    discription=models.CharField(max_length=100,null=True,blank=True)
    image=models.FileField(upload_to='product/', null=True,blank=True)
    status=models.CharField(max_length=100,null=True,blank=True)

class UserTable(models.Model):
    name=models.CharField(max_length=50,null=True,blank=True)
    phone=models.BigIntegerField(null=True,blank=True)
    email=models.CharField(max_length=50,null=True,blank=True)
    LOGINID=models.ForeignKey(LoginTable,on_delete=models.CASCADE,null=True,blank=True)

class ProductRequestTable(models.Model):
    MANAGERID=models.ForeignKey(ManagerTable,on_delete=models.CASCADE,null=True,blank=True)
    PRODUCTID=models.ForeignKey(ProductTable,on_delete=models.CASCADE,null=True,blank=True)
    quantity=models.IntegerField(null=True,blank=True)
    date=models.DateField(auto_now_add=True,null=True,blank=True)
    status=models.CharField(default='pending',max_length=100,null=True,blank=True)

class ComplaintTable(models.Model):
   PRODUCTID=models.ForeignKey(ProductTable,on_delete=models.CASCADE,null=True,blank=True)
   USERID=models.ForeignKey(UserTable,on_delete=models.CASCADE,null=True,blank=True)
   complaint=models.CharField(max_length=100,null=True,blank=True)
   replay=models.CharField(max_length=100,null=True,blank=True)
   date=models.DateField(auto_now_add=True,null=True,blank=True)
    
class feedbackTable(models.Model):
    feedback=models.CharField(max_length=100,null=True,blank=True)
    PRODUCTID=models.ForeignKey(ProductTable,on_delete=models.CASCADE,null=True,blank=True)
    USERID=models.ForeignKey(UserTable,on_delete=models.CASCADE,null=True,blank=True)
    date=models.DateField(auto_now_add=True,null=True,blank=True)
    rating=models.FloatField(null=True,blank=True)

class StockTable(models.Model):
    PRODUCTREQID=models.ForeignKey(ProductRequestTable,on_delete=models.CASCADE,null=True,blank=True)
    quantity=models.FloatField(null=True,blank=True)
    retail_price=models.FloatField(null=True,blank=True)
    status=models.CharField(max_length=100,null=True,blank=True, default="Available")

class OrderTable(models.Model):
    USERID=models.ForeignKey(UserTable,on_delete=models.CASCADE,null=True,blank=True)
    STOCKID=models.ForeignKey(StockTable,on_delete=models.CASCADE,null=True,blank=True)
    totalammount=models.FloatField(null=True,blank=True)
    orderdate=models.DateField(auto_now_add=True,null=True,blank=True)
    paymentstatus=models.CharField(max_length=100,null=True,blank=True, default="pending")
    orderquantity=models.FloatField(null=True,blank=True)
    status=models.CharField(max_length=100,null=True,blank=True, default="pending")