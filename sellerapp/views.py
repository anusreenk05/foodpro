# from django.shortcuts import render, redirect
# from django.contrib import messages
# from .models import seller_register

# # Create your views here.
# def index(request):
#     return render(request,'index.html')
# def reg(request):
#   if request.method=="POST":return render(request,'sellerregister.html')
        
#         First_Name=request.POST.get('First_Name')
#         Email=request.POST.get('Email_Address')
#         Number=request.POST.get('MobileNumber')
#         psw = request.POST.get('psw')
#         pswrepeat=request.POST.get('pswrepeat')
        
        
#         if psw==pswrepeat:
#             if seller_register.objects.filter(MobileNumber=Number).exists():
#                 messages.info(request,'Phone Number Already Exists')
#             elif seller_register.objects.filter(Email_Address=Email).exists():
#                 messages.info(request,'Email Already Exists')
#             else:
#                 data=seller_register(Name=First_Name,Email_Address=Email,MobileNumber=Number,psw=psw)
#                 data.save()
#                 messages.success(request,"Registered Successfully....Please Login!!!")
#                 return redirect('login')
#         else:
#             messages.info(request,'Password No Match')

#         return render(request,'sellerregister.html')
   
    

# def login(request):
#     return render(request,'sellerlogin.html')
# def sellerhome(request):
#     return render(request,'sellerhome.html')
# def add_product(request):
#     return render(request,'add_product.html')
# def view_product(request):
#     return render(request,'view_product.html')
# def product_details(request):
#     return render(request,'product_details.html')
# def booking_details(request):
#     return render(request,'booking_details.html')
# def seller_profile(request):
#     return render(request,'seller_profile.html')

from django.shortcuts import render, redirect
from django.contrib import messages
from .models import seller_register
# sellerapp/views.py

from .models import Menu_Details, seller_register
import os


# Create your views here.
def index(request):
    return render(request, 'index.html')

def reg(request):
    if request.method == "POST":
        First_Name = request.POST.get('First_Name')
        Email = request.POST.get('Email_Address')
        Number = request.POST.get('MobileNumber')
        psw = request.POST.get('psw')
        pswrepeat = request.POST.get('pswrepeat')

        if psw == pswrepeat:
            if seller_register.objects.filter(MobileNumber=Number).exists():
                messages.info(request, 'Phone Number Already Exists')
            elif seller_register.objects.filter(Email_Address=Email).exists():
                messages.info(request, 'Email Already Exists')
            else:
                data = seller_register(Name=First_Name, Email_Address=Email, MobileNumber=Number, psw=psw)
                data.save()
                # return redirect('login/')
                messages.success(request, "Registered Successfully....Please Login!!!")
                return redirect('login')
        else:
            messages.info(request, 'Password No Match')

    return render(request, 'sellerregister.html')


def login(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        psw = request.POST.get('psw')
        
        user = seller_register.objects.filter(Email_Address=email, psw=psw).first()
        if user:
            request.session['email'] = user.Email_Address
            request.session['id'] = user.id
            messages.success(request, 'Logged in successfully')
            return redirect('sellerhome')
        else:
            messages.info(request, 'Email or Password Incorrect')
            
    return render(request, 'sellerlogin.html')


def sellerhome(request):
    return render(request, 'sellerhome.html')

# def add_product(request):
#     if request.method=="POST":
#         product=request.POST.get('product')
#         price=request.POST.get('productpri')
#         Type=request.POST.get('Type')
#         image=request.FILES.get('IMG')
#         seller=request.session['id']
#         food=Menu_Details(FoodName=product,
#                           price=price,
#                           type=Type,
#                           seller_id=seller),
#                            image=image
        
        
        
#         food.save()
#         messages.success(request,"successfully added")

#     return render(request, 'add_product.html')
def add_product(request):
    if request.method == "POST":
        product = request.POST.get('product')
        price = request.POST.get('productpri')
        Type = request.POST.get('Type')
        image = request.FILES.get('IMG')
        seller = request.session['id']

        food = Menu_Details(
            Productname=product,
            Producttpri=price,
            Producttype=Type,
            image=image,
            seller_id=seller
        )
        food.save()
        messages.success(request, "Product successfully added")

    return render(request, 'add_product.html')



def view_product(request):
    fd=Menu_Details.objects.filter(seller=request.session['id'])
    return render(request, 'view_product.html',{'fds':fd})

def product_details(request,id):
    pd=Menu_Details.objects.get(id=id)
    return render(request, 'product_details.html',{'pd':pd})

def booking_details(request):
    return render(request, 'booking_details.html')

def seller_profile(request): 
    return render(request, 'seller_profile.html')

def deleteprod(request,fid):
    food=Menu_Details.objects.get(id=fid)
    food.delete()
    return redirect('view_product')

def updateprod(request,fid):
    food=Menu_Details.objects.get(id=fid)
    if request.method == "POST":
        if len(request.FILES)!=0:
            if len(food.image)>0:
                os.remove(food.image.path)
            food.image = request.FILES.get('IMG')


        food.Producttpri = request.POST.get('productpri')
        food.Producttype = request.POST.get('Type')
        # food.image = request.FILES.get('IMG')
        food.Productname = request.POST.get('product')

        food.save()
        return redirect("view_product")
    # food.update()
    # return redirect('view_product')
    return render(request, 'updateprod.html',{'fd':food})

