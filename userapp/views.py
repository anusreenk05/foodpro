
# from django.shortcuts import render, redirect
# from django.contrib import messages
# from .models import *
# from .models import Menu_Details

# # Create your views here.
# def userregister(request):
#     if request.method == "POST":
#         First_Name = request.POST.get('First_Name')
#         Email = request.POST.get('Email_Address')
#         Number = request.POST.get('MobileNumber')
#         psw = request.POST.get('psw')
#         pswrepeat = request.POST.get('pswrepeat')
#         Image = request.FILES.get('Image')
#         Address = request.POST.get('Address')
        



#         if psw == pswrepeat:
#             if user_register.objects.filter(MobileNumber=Number).exists():
#                 messages.info(request, 'Phone Number Already Exists')
#             elif user_register.objects.filter(Email_Address=Email).exists():
#                 messages.info(request, 'Email Already Exists')
#             else:
#                 data = user_register(Name=First_Name, Email_Address=Email, MobileNumber=Number, psw=psw,Image=Image,Address=Address)
#                 data.save()
#                 # return redirect('login/')
#                 messages.success(request, "Registered Successfully....Please Login!!!")
#                 return redirect('userlogin')
#         else:
#             messages.info(request, 'Password No Match')

#     return render(request, 'user/userregister.html')


# def userlogin(request):
#     if request.method == 'POST':
#         email = request.POST.get('email')
#         psw = request.POST.get('psw')
        
#         user = user_register.objects.filter(Email_Address=email, psw=psw).first()
#         if user:
#             request.session['email'] = user.Email_Address
#             request.session['id'] = user.id
#             messages.success(request, 'Logged in successfully')
#             return redirect('userhome')
#         else:
#             messages.info(request, 'Email or Password Incorrect')
            
#     return render(request, 'user/userlogin.html')


# def userhome(request):
#     return render(request, 'user/userhome.html')

# def userview_product(request):
#     fd=Menu_Details.objects.all()
#     return render(request, 'user/userview_product.html',{'fds':fd})

# def userproduct_Details(request,id):
#     pd=Menu_Details.objects.get(id=id)
#     return render(request, 'user/userproduct_Details.html',{'pd':pd})

# def ProductBooking(request,cid):
#     view=Menu_Details.objects.get(id=cid)
#     f=view.id 
#     m=view.seller.id
#     if request.method=="POST":
    
#      return render(request, 'ProductBooking.html')

# def userProfile(request): 
#     return render(request, 'userProfile.html')

# def userBooking_Details(request):
#     return render(request,'userBooking_Details.html')


from django.shortcuts import render, redirect
from django.contrib import messages
from .models import *
from .models import user_register
# from .models import user_register
from sellerapp.models import Menu_Details



def userregister(request):
    if request.method == "POST":
        First_Name = request.POST.get('First_Name')
        Email = request.POST.get('Email_Address')
        Number = request.POST.get('MobileNumber')
        psw = request.POST.get('psw')
        pswrepeat = request.POST.get('pswrepeat')
        Image = request.FILES.get('Image')
        address = request.POST.get('address')

        if psw == pswrepeat:
            if user_register.objects.filter(MobileNumber=Number).exists():
                messages.info(request, 'Phone Number Already Exists')
            elif user_register.objects.filter(Email_Address=Email).exists():
                messages.info(request, 'Email Already Exists')
            else:
                data = user_register(Name=First_Name, Email_Address=Email, MobileNumber=Number, psw=psw, Image=Image, address=address)
                data.save()
                messages.success(request, "Registered Successfully....Please Login!!!")
                return redirect('userlogin')  # ✅ No change needed if name='userlogin'
        else:
            messages.info(request, 'Passwords do not match')

    return render(request, 'user/userregister.html')


def userlogin(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        psw = request.POST.get('psw')
        user = user_register.objects.filter(Email_Address=email, psw=psw).first()
        if user:
            request.session['email'] = user.Email_Address
            request.session['id'] = user.id
            messages.success(request, 'Logged in successfully')
            return redirect('userhome')
        else:
            messages.info(request, 'Email or Password Incorrect')
            
    return render(request, 'user/userlogin.html')


def userhome(request):
    # Optional session check
    if 'email' not in request.session:
        messages.info(request, 'Please login first')
        return redirect('userlogin')
    return render(request, 'user/userhome.html')


def userview_product(request):
    fd = Menu_Details.objects.all()
    return render(request,'user/userview_product.html',{'fds': fd})


def userproduct_details(request, id):
    pd = Menu_Details.objects.get(id=id)
    return render(request, 'user/userproduct_Details.html', {'pd': pd})


# def ProductBooking(request, cid):
#     view = Menu_Details.objects.get(id=cid)
#     if request.method == "POST":
#         # Handle booking logic here (save to DB etc.)
#         messages.success(request, 'Booking successful')
#         return redirect('userbooking_details')  # after booking show booking details

#     return render(request, 'user/ProductBooking.html', {'view': view})


def user_profile(request): 
     return render(request, 'user/userProfile.html')


def userBooking_Details(request):
     return render(request, 'user/userBooking_Details.html')


def ProductBooking(request, cid):
    view = Menu_Details.objects.get(id=cid)

    if request.method == "POST":
        Quantity = request.POST.get('Quantity')

        Booking_tb.objects.create(
            Productname=view.Productname,
            Producttype=view.Producttype,
            Producttpri=view.Producttpri,
            Quantity=Quantity,
            user_id=request.session['id'],
            seller_id=view.seller.id,
            food_id=view.id,
            Book=True
        )

        return redirect('userhome')

    return render(request, 'user/ProductBooking.html', {'fd': view})

       