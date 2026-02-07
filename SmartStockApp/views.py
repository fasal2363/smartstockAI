from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views import View

from .forms import *
from SmartStockApp.models import *

# Create your views here.
class LoginView(View):
    def get(self,request):
        return render(request,'login.html')
    def post(self,request):
        username=request.POST.get('username')
        password=request.POST.get('password')
        print(username,password)
        try:
            obj=LoginTable.objects.get(username=username,password=password)
            request.session['user_id']=obj.id
            if obj.usertype == 'admin':
                return HttpResponse('''<script>alert("login successful");window.location='/viewhomepage'</script>''')
            elif obj.usertype == 'company':
                return HttpResponse('''<script>alert("login successful");window.location='/manufact_homepage'</script>''')
            elif obj.usertype == 'manager':
                return HttpResponse('''<script>alert("login successful");window.location='/ManagerHomepage'</script>''')
            elif obj.usertype == 'user':
                return HttpResponse('''<script>alert("login successful");window.location='/user_homepage'</script>''')
            else:
                return HttpResponse('''<script>alert("invalid user");window.location='/'</script>''')
            
        except LoginTable.DoesNotExist:
            return HttpResponse('''<script>alert("invalid cradentials");window.location='/'</script>''')

class VerifyManufactureCompany(View):
    def get(self,request):
        obj=ManufacturingCompanyTable.objects.all()
        return render(request,'administration/VerifyManufactur.html',{'manufactur':obj})
    
class ViewUsers(View):
    def get(self,request):
        obj=UserTable.objects.all()
        return render(request,'administration/Viewuser.html',{'Userview':obj})
    
class Viewcomplaintssendreply(View):
    def get(self,request):
        obj=ComplaintTable.objects.all()
        return render(request,'administration/ViewComplaint.html',{'viewcomplaint':obj})

class viewfeedback(View):
     def get(self,request):
        obj=feedbackTable.objects.all()
        return render(request,'administration/viewfeedback.html',{'viewfeedback':obj})
     
class viewhomepage(View):
    def get(self,request):
        return render(request,'administration/homepage.html')
    
class ApproveManufacture(View):
    def get(self,request,login_id):
        obj=LoginTable.objects.get(id=login_id)
        obj.usertype = "manufacture"
        obj.save()
        return HttpResponse('''<script>alert("successfuly approveld");window.location='/VerifyManufactur.html'</script>''')
    
class CompanyManufacture(View):
    def get(self,request,login_id):
        obj=LoginTable.objects.get(id=login_id)
        obj.usertype = "rejected"
        obj.save()
        return HttpResponse('''<script>alert("rejected");window.location='/VerifyManufactur.html'</script>''')
    
class ManufacterReg(View):
    def get(self,request):
        return render(request,'manufacter_modul/manufact_reg.html')
    
    def post(self,requst):
        company=manufactureForm(requst.POST)
        if company.is_valid():
            reg=company.save(commit=False)
            company=LoginTable.objects.create(username=reg.name,password=requst.POST['password'],usertype='company')
            reg.LOGINID = company
            reg.save()
            return redirect('/')
        
class ViewProduct(View):
    def get(self,request):
        obj=ProductTable.objects.all()
        return render(request,'manufacter_modul/View_prod.html',{'manager':obj})
    
class AddProduct(View):
    def get(self,request):
        c=ManufacturingCompanyTable.objects.all()
        print(c)
        return render(request,'manufacter_modul/AddProduct.html',{'companies':c})
    def post(self,request):
        c=ProductForm(request.POST ,request.FILES)
        if c.is_valid():
           c.save()
           return redirect('/viewproduct')    

class Manufacture_Homepage(View):
    def get(self,request):
        return render(request,'manufacter_modul/manufact_homepage.html')
    
class ViewShopReq(View):
    def get(self,request):
        obj=ProductRequestTable.objects.all()
        return render(request,'manufacter_modul/View_Shopreq.html',{'shopreq':obj})
    
class AcceptProdReq(View):
    def get(self,request,id):
        c=ProductRequestTable.objects.get(id=id)
        c.status="accept"
        productid = c.PRODUCTID.id
        product = ProductTable.objects.get(id=productid)
        quantity = product.quantity - c.quantity 
        product.quantity = quantity
        c.save()
        product.save()

        StockTable.objects.create(
            PRODUCTREQID=c,
            quantity=c.quantity,
            retail_price=product.price,
            status='Available'
        )
        return redirect('/View_Shopreq')

class RejectProdReq(View):
    def get(self,request,id):
        c=ProductRequestTable.objects.get(id=id)
        c.status="Reject"
        c.save()
        return redirect('/View_Shopreq')

class ViewManager(View):
    def get(self,request):
        c=ManagerTable.objects.all()
        return render(request,'administration/ViewManager.html',{'manager':c})
    
class AddManager(View):
    def get(self,request):
        return render(request,'administration/AddManager.html')
    
    def post(self,requst):
        manager=ManagerForm(requst.POST,requst.FILES)
        if manager.is_valid():
            reg=manager.save(commit=False)
            manager=LoginTable.objects.create(username=reg.name,password=requst.POST['password'],usertype='manager')
            reg.LOGINID = manager
            reg.save()
            return redirect('/ViewManager')
        
class ManagerHomepage(View):
    def get(self,request):
        return render(request,'manager_modul/ManagerHomepage.html')
    
class ManagerViewProd(View):
    def get(self,request):
        obj=ProductTable.objects.all()
        return render(request,'manager_modul/ManagerViewproduct.html',{'manager':obj})
    


class ReqProd(View):

    def post(self, request):
        pid = request.POST.get('pid')
        qty = request.POST.get('quantity')
        managerid=ManagerTable.objects.get(LOGINID__id= request.session['user_id'])

        product = ProductTable.objects.get(id=pid)
        product.status = 'requested'
        product.save()

        ProductRequestTable.objects.create(
            MANAGERID=managerid,
            PRODUCTID=product,
            quantity=qty,
            status='requested'
        )

        return redirect('/ManagerViewProd')
    
class ViewStock(View):
    def get(self,request):
        c=StockTable.objects.filter(PRODUCTREQID__MANAGERID__LOGINID__id=request.session['user_id'])
        return render(request,'manager_modul/Viewstock.html',{'product':c})
    
class UpdatePrice(View):
    def post(self,request,id):
        new_price = request.POST.get('retail_price')

        stock_item = StockTable.objects.get(id=id)
        stock_item.retail_price = new_price
        stock_item.save()

        return redirect('/ViewStock')
    
class UserReg(View):
    def get(self,request):
        return render(request,'user_modul/UserReg.html')
    
    def post(self,requst):
        user=UserForm(requst.POST)
        if user.is_valid():
            reg=user.save(commit=False)
            user=LoginTable.objects.create(username=reg.email,password=requst.POST['password'],usertype='user')
            reg.LOGINID = user
            reg.save()
            return redirect('/')

class UserHomepage(View):
    def get(self,request):
        return render(request,'user_modul/User_Homepage.html')
    
class viewuserproduct(View):
    def get(self,request):
        obj=StockTable.objects.all()
        return render(request,'user_modul/UserViewProduct.html',{'userproduct':obj})
    
class UserPlaceOrder(View):
    def post(self,request,id):
        stock_item = StockTable.objects.get(id=id)
        quantity = request.POST.get('quantity')
        stock_item.quantity -= int(quantity)
        stock_item.save()

        user = UserTable.objects.get(LOGINID__id=request.session['user_id'])
        OrderTable.objects.create(
            USERID=user,
            STOCKID=stock_item,
            totalammount=stock_item.retail_price * int(quantity),
            orderquantity=quantity
        )

        return redirect('/UserViewProduct')

class UserOrderHistory(View):
    def get(self,request):
        obj=OrderTable.objects.filter(USERID__LOGINID__id=request.session['user_id'])
        return render(request,'user_modul/UserOderHistory.html',{'orderhistory':obj})