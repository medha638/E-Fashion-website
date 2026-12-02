from django.conf import settings
from django.core.files.storage import FileSystemStorage
import os, sys
import hashlib
from django.shortcuts import render,redirect
from .models import RegisterData,ContactData,UserOrder,productdetails,customerOrder
from .form import RegisterForm,LoginForm,ContactForm,PasswordForm,AddTabletForm
from django.http import HttpResponse
from django.contrib.auth.models import User
from django.contrib import auth
from datetime import date

def adminhome(request):
    if request.method=="POST":
        action=request.POST.get("btnsubmit","")
        cid=request.POST.get("hdpid","")
        if(action=="Approve"):
            r=customerOrder.objects.filter(id=cid)
            today = date.today()
            corderdate=today.strftime("%d/%m/%Y")
            r.update(status=3,currentstatus="APPROVED")
            if customerOrder.objects.filter(status=2).exists():
                tData = customerOrder.objects.filter(status=2)
                return render(request,'ecloth/adminhome.html',{'tData':tData,"msg":"Order Accepted"})
            else:    
                return render(request,'ecloth/adminhome.html',{"msg":"Order Accepted"})
        else:
            r=customerOrder.objects.filter(id=cid)
            today = date.today()
            corderdate=today.strftime("%d/%m/%Y")
            r.update(status=-1,currentstatus="REJECTED(OUT OF STOCK)")
            if customerOrder.objects.filter(status=2).exists():
                tData = customerOrder.objects.filter(status=2)
                return render(request,'ecloth/adminhome.html',{'tData':tData,"msg":"Order REJECTED"})
            else:    
                return render(request,'ecloth/adminhome.html',{"msg":"Order REJECTED"})
        if customerOrder.objects.filter(status=2).exists():
            tData = customerOrder.objects.filter(status=2)
            return render(request,'ecloth/adminhome.html',{'tData':tData,"msg":"Order Accepted"})
        else:
            return render(request,'ecloth/adminhome.html',{"msg":"No New Orders"})
    else:
        if customerOrder.objects.filter(status=2).exists():
            tData = customerOrder.objects.filter(status=2)
            return render(request,'ecloth/adminhome.html',{'tData':tData})
        else:
            return render(request,'ecloth/adminhome.html',{"msg":"No New Orders"})
def customeraddress(request):
    data=request.GET.get("caddress","")
    print(data)


def adminapprovedorders(request):
    if request.method=="POST":
        action=request.POST.get("btnsubmit","")
        cid=request.POST.get("hdpid","")
        pcid=request.POST.get("pcustomerid",'')
        if(action=="Delivered"):
            r=customerOrder.objects.filter(id=cid)
            today = date.today()
            corderdate=today.strftime("%d/%m/%Y")
            r.update(status=4,currentstatus="ORDER DELIVERED")
            if customerOrder.objects.filter(status=3).exists():
                tData = customerOrder.objects.filter(status=3)
                return render(request,'ecloth/adminapprovedorders.html',{'tData':tData,"msg":"Order Delivered"})
            else:    
                return render(request,'ecloth/adminapprovedorders.html',{"msg":"Order Delivered"})
        elif(action=="Cancel"):
            r=customerOrder.objects.filter(id=cid)
            today = date.today()
            corderdate=today.strftime("%d/%m/%Y")
            r.update(status=-1,currentstatus="REJECTED(By Customer)")
            if customerOrder.objects.filter(status=3).exists():
                tData = customerOrder.objects.filter(status=3)
                return render(request,'ecloth/adminapprovedorders.html',{'tData':tData,"msg":"Order REJECTED(By Customer)"})
            else:    
                return render(request,'ecloth/adminapprovedorders.html',{"msg":"Order REJECTED(By Customer)"})
        elif(action=="Customer Details"):
            print("am in elif")
            r=RegisterData.objects.get(id=pcid)
            print(r.dob)
            if customerOrder.objects.filter(id=cid).exists():
                caddress=r.dob
                tData = customerOrder.objects.filter(status=3)                
                return render(request,'ecloth/adminapprovedorders.html',{'tData':tData,"caddress":caddress})
        if customerOrder.objects.filter(status=3).exists():
            tData = customerOrder.objects.filter(status=3)
            return render(request,'ecloth/adminapprovedorders.html',{'tData':tData,"msg":"Order Delivered"})
        else:
            return render(request,'ecloth/adminapprovedorders.html',{"msg":"No New Orders"})
    else:
        if customerOrder.objects.filter(status=3).exists():
            tData = customerOrder.objects.filter(status=3)
            return render(request,'ecloth/adminapprovedorders.html',{'tData':tData})
        else:
            return render(request,'ecloth/adminapprovedorders.html',{"msg":"No New Orders"})

def adminrejectedorders(request):
    if customerOrder.objects.filter(status=-1).exists():
        tData = customerOrder.objects.filter(status=-1)
        return render(request,'ecloth/adminrejectedorders.html',{'tData':tData})
    else:
        return render(request,'ecloth/adminrejectedorders.html',{"msg":"No Rejected Orders "})

def admindeliveredorders(request):
    if customerOrder.objects.filter(status=4).exists():
        tData = customerOrder.objects.filter(status=4)
        return render(request,'ecloth/admindeliveredorders.html',{'tData':tData})
    else:
        return render(request,'ecloth/admindeliveredorders.html',{"msg":"No Orders Delivered"})


def uservieworder(request):
    try:
        tData = UserOrder.objects.filter(username=request.session["userid"])
        return render(request,'ecloth/uservieworder.html',{'tData':tData})
    except Exception as e:
        return HttpResponse(e)

def adminviewcustomer(request):
    try:
    	if request.method=="POST":
    		cid=request.POST.get("cid","")
    		r=RegisterData.objects.get(id=cid)
    		r.softdelete=1
    		r.save()
    		if RegisterData.objects.filter(softdelete=0).exists():
	        	tData = RegisterData.objects.filter(softdelete=0)
	        	return render(request,'ecloth/adminviewcustomer.html',{'tData':tData,"msg":"Block request sent"})
    	if RegisterData.objects.filter(softdelete=0).exists():
	        tData = RegisterData.objects.filter(softdelete=0)
	        return render(request,'ecloth/adminviewcustomer.html',{'tData':tData})
    except Exception as e:
        return HttpResponse(e)

def home(request):
    if request.method == 'POST':
        uname1 = request.POST.get('txtusername','')
        pass1 = request.POST.get('txtpassword','')
        if(uname1=="admin" and pass1=="admin123"):
            if customerOrder.objects.filter(status=2).exists():
                tData = customerOrder.objects.filter(status=2)
                return render(request,'ecloth/adminhome.html',{'tData':tData})
            else:
                return render(request,'ecloth/adminhome.html')
        elif RegisterData.objects.filter(username=uname1,password1=pass1,softdelete="0").exists():
            dd=RegisterData.objects.get(username=uname1,password1=pass1,softdelete="0")
            request.session['userid'] =dd.id;
            request.session['username'] = uname1;
            if productdetails.objects.filter(softdelete=0).exists():
                tData = productdetails.objects.filter(softdelete=0)
                return render(request,'ecloth/userhome.html',{'tData':tData})
            else:
                return render(request,"ecloth/userhome.html",{"msg":"Items not yet added"})
            
        else:
            if productdetails.objects.filter(softdelete=0).exists():
                tData = productdetails.objects.filter(softdelete=0)
                return render(request,'ecloth/home.html',{'tData':tData,"msg":"Invalid Username or Password"})
    else:
        if productdetails.objects.filter(softdelete=0).exists():
            tData = productdetails.objects.filter(softdelete=0)
            return render(request,'ecloth/home.html',{'tData':tData})
        else:
            return render(request,'ecloth/home.html')



def userhome(request):
    if request.method == 'POST':
        co=customerOrder()
        co.customerid=request.session['userid']
        username=request.session['username']
        co.productid = request.POST.get('hdpid','')
        co.pname = request.POST.get('pname','')
        co.description = request.POST.get('description','')
        co.cost = request.POST.get('cost','')
        co.quantity = request.POST.get('qty','')
        co.currentstatus="PENDING"
        pcost=request.POST.get('cost','')
        pqty=request.POST.get('qty','')    
        co.totalcost=float(pcost)*int(pqty)
        today = date.today()
        co.orderdate=today.strftime("%d/%m/%Y")
        co.filename=request.POST.get('filename','')
        co.status="1"
        co.save()
        if productdetails.objects.filter(softdelete=0).exists():
            tData = productdetails.objects.filter(softdelete=0)
            return render(request,'ecloth/userhome.html',{'tData':tData,'msg':'Product Added to Cart'})
        else:
            return render(request,'ecloth/userhome.html',{'msg':'Product Added to Cart'})

    else:
        if productdetails.objects.filter(softdelete=0).exists():
            tData = productdetails.objects.filter(softdelete=0)
            return render(request,'ecloth/userhome.html',{'tData':tData})

def login(request):
    if request.method == 'POST':
        lform = LoginForm(request.POST)
        if lform.is_valid():
            uname1 = lform.cleaned_data.get('username','')
            pass1 = lform.cleaned_data.get('password1','')
            if(uname1=="admin" and pass1=="admin123"):
                if customerOrder.objects.filter(status=2).exists():
                    tData = customerOrder.objects.filter(status=2)
                    return render(request,'ecloth/adminhome.html',{'tData':tData})
                else:
                    return render(request,'ecloth/adminhome.html')
            else:
                if customerOrder.objects.filter(username=uname1,password1=pass1,softdelete="0").exists():
                	dd=RegisterData.objects.get(username=uname1,password1=pass1,softdelete="0")
                	request.session['userid'] =dd.id;
                	request.session['username'] = uname1;
                	return render(request, 'ecloth/userhome.html',{"msg":""})
                else:
                    lform=LoginForm()
                    return render(request,"ecloth/login.html",{'lform':lform})
    else:
        lform=LoginForm()
        return render(request,"ecloth/login.html",{'lform':lform})

def addproduct(request):
    if request.method=="POST":
        if len(request.FILES) != 0:
            myfile = request.FILES['upfile']
            fs = FileSystemStorage()
            filename = fs.save(myfile.name, myfile)
            uploaded_file_url = fs.url(filename)
        else:   
            uploaded_file_url="NOFILE"
        msg=productdetails()
        msg.pname=request.POST.get("txtproductname","")
        msg.cost=request.POST.get("txtproductcost","")
        msg.description=request.POST.get("txtproductdescription","")
        today = date.today()
        msg.currentdate=today.strftime("%d/%m/%Y")
        msg.filename=uploaded_file_url
        msg.softdelete="0"
        msg.save()
        return render(request, 'ecloth/adminaddproduct.html',{'msg':'Product Added successfully'})

    else:
        return render(request, 'ecloth/adminaddproduct.html')




def regview(request):
    if request.method == 'POST':
        rform = RegisterForm(request.POST)
        if rform.is_valid():
            first_name = request.POST.get('first_name','')
            last_name = request.POST.get('last_name', '')
            gender = rform.cleaned_data.get('gender', '')
            username = request.POST.get('username', '')
            password1 = request.POST.get('password1', '')
            password2 = request.POST.get('password2', '')
            email = request.POST.get('email', '')
            mobile = request.POST.get('mobile', '')
            dob = rform.cleaned_data.get('dob', '')
            data = RegisterData(
                first_name=first_name,
                last_name=last_name,
                gender=gender,
                username=username,
                password1=password1,
                password2=password2,
                email=email,
                mobile=mobile,
                dob=dob
            )
            data.save()
            rform = RegisterForm()
            return render(request, 'ecloth/registration.html', {'rform':rform,'msg':'Registered sucessfully'})
            
        # lform = LoginForm()
        # return render(request,'reg.html',{'lform':lform})
    else:
        rform = RegisterForm()
        return render(request,'ecloth/registration.html',{'rform':rform})
def logout_view(request):
    auth.logout(request)
    return render(request, 'ecloth/medical_home.html', {'msg': "LogOut Success"})


def contact(request):
    if request.method == 'POST':
        cform = ContactForm(request.POST)
        if cform.is_valid():
            name = request.POST.get('name','')
            gender = cform.cleaned_data.get('gender','')
            email = request.POST.get('email','')
            mobile = request.POST.get('mobile','')
            about = request.POST.get('about','')
        data = ContactData(
                name = name,
                gender = gender,
                email = email,
                mobile = mobile,
                about = about
            )
        data.save()
        cform = ContactForm()
        return render(request,'ecloth/contact.html', {'cform':cform,'msg':'Query Submitted Successfully'})
    else:
        return render(request,'ecloth/contact.html')


def forgotpassword(request):
    if request.method == 'POST':
        pform = PasswordForm(request.POST)
        if pform.is_valid():
            uname1 = pform.cleaned_data.get('username')
            pass1 = pform.cleaned_data.get('password1')
            pass2 = pform.cleaned_data.get('password2')

            try:
                x=RegisterData.objects.filter(username = uname1)
                if pass1 == pass2:
                    x.update(password1 = pass1)
                    x.update(password2 = pass2)
                    return redirect('/#/')
                else:
                    return HttpResponse("Password mismatch")

            except RegisterData.DoesNotExist:
                return HttpResponse("User not found")
        else:
            return HttpResponse("Invalid form")
    else:
        pform = PasswordForm()
        return render(request,'ecloth/medical_forgetpassword.html',{'pform':pform})
def index(request):
    return render(request,'ecloth/static.html')
def logout(request):
    return redirect('/#/')

def viewcart(request):
    if request.method=="POST":
        action=request.POST.get("btnsubmit","")
        if(action=="Remove"):
            cid=request.POST.get("hdpid","")
            r=customerOrder.objects.get(id=cid)
            r.delete()
            if customerOrder.objects.filter(customerid=request.session["userid"],status="1").exists():
                tData = customerOrder.objects.filter(customerid=request.session["userid"],status="1")
                return render(request,'ecloth/viewcart.html',{'tData':tData,"msg":"Product Deleted"})
            else:
                return render(request,'ecloth/viewcart.html',{"msg":"Product Deleted"})
        else:
            cid=request.POST.get("hdpid","")
            pcustomerid=request.session["userid"]
            r=customerOrder.objects.filter(id=cid,customerid=pcustomerid)
            today = date.today()
            corderdate=today.strftime("%d/%m/%Y")
            r.update(status=2,orderdate=corderdate)
            if customerOrder.objects.filter(customerid=request.session["userid"],status="1").exists():
                tData = customerOrder.objects.filter(customerid=request.session["userid"],status="1")
                return render(request,'ecloth/viewcart.html',{'tData':tData,"msg":"Product Ordered"})
            else:
                return render(request,'ecloth/viewcart.html',{"msg":"Product Ordered"})
        if customerOrder.objects.filter(customerid=request.session["userid"],status="1").exists():
            tData = customerOrder.objects.filter(customerid=request.session["userid"],status="1")
            return render(request,'ecloth/viewcart.html',{'tData':tData})
        else:
            if customerOrder.objects.filter(customerid=request.session["userid"],status="1").exists():
                tData = productdetails.objects.filter(customerid=request.session["userid"],status="1")
                return render(request,'ecloth/viewcart.html',{'tData':tData})
    else:
        if customerOrder.objects.filter(customerid=request.session["userid"],status="1").exists():
            tData = customerOrder.objects.filter(customerid=request.session["userid"],status="1")
            return render(request,'ecloth/viewcart.html',{'tData':tData})
        else:
            return render(request,'ecloth/viewcart.html',{"msg":"No Items in Cart"})

def myorders(request):
    paymentfile="/media/payment.png"
    print(paymentfile)
    if customerOrder.objects.filter(customerid=request.session["userid"]).exists():
            tData = customerOrder.objects.filter(customerid=request.session["userid"])
            return render(request,'ecloth/uservieworder.html',{'tData':tData,"paymentfile":paymentfile})
    else:
        return render(request,'ecloth/uservieworder.html',{"msg":"No Recent Purchases"})



def adminviewproduct(request):
    if request.method=="POST":
        cid=request.POST.get("hdpid","")
        r=productdetails.objects.get(id=cid)
        r.softdelete=1
        r.save()
        if productdetails.objects.filter(softdelete=0).exists():
            tData = productdetails.objects.filter(softdelete=0)
            return render(request,'ecloth/adminviewproduct.html',{'tData':tData,"msg":"Product Deleted"})
        else:
            return render(request,'ecloth/adminviewproduct.html',{"msg":"Product Deleted"})
    else:
        if productdetails.objects.filter(softdelete=0).exists():
            tData = productdetails.objects.filter(softdelete=0)
            return render(request,'ecloth/adminviewproduct.html',{'tData':tData})
        else:
            return render(request,'ecloth/adminviewproduct.html',{"msg":"No Products"})

def user(request):
    try:
        return render(request,'ecloth/userhome.html')
    except Exception as e:
        return HttpResponse(e)
        
    
    