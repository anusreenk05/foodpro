# from django.urls import path
# from sellerapp import views 


# urlpatterns = [
#     path('',views.index,name="index"),
#     path('index.html', views.index, name='index_html'),
#     path('register/',views.reg,name="register"),
#     path('login',views.login,name="login"),
#     path('sellerhome/',views.sellerhome,name="sellerhome"),
#     path('add_product',views.add_product,name="add_product"),
#     path('view_product',views.view_product,name="view_product"),
#     path('product_details/',views.product_details,name="product_details"),
#     path('seller_profile/',views.product_details,name="seller_profile"),
    
#     ]
from django.urls import path
from userapp import views 


urlpatterns = [
    
    path('register/', views.userregister, name="userregister"),  
    path('login/', views.userlogin, name="userlogin"),
    path('home/', views.userhome, name="userhome"),


   
    # path('userregister/',views.register,name="userregister"),
    # path('userlogin/',views.login,name="userlogin"),
    # path('userhome/',views.sellerhome,name="userhome"),
    
     path('userview_product/',views.userview_product,name="userview_product"),
     path('userproduct_Details/<int:id>/',views.userproduct_details,name="userproduct_Details"),
     path('ProductBooking/<int:cid>',views.ProductBooking,name="ProductBooking"),
     path('userProfile/',views.user_profile,name="userProfile"),
     path('userBooking_Details/',views.userBooking_Details,name="userBooking_Details"),
    

    
    ]