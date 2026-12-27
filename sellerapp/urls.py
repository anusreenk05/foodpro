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
from sellerapp import views 


urlpatterns = [
    path('',views.index,name="index"),
    path('index.html', views.index, name='index_html'),
    path('register/',views.reg,name="register"),
    path('login/',views.login,name="login"),
    path('sellerhome/',views.sellerhome,name="sellerhome"),
    path('add_product/',views.add_product,name="add_product"),
    path('view_product/',views.view_product,name="view_product"),
    path('product_details/<int:id>/',views.product_details,name="product_details"),
    path('booking_details/',views.booking_details,name="booking_details"),
    path('seller_profile/',views.seller_profile,name="seller_profile"),
    path('deleteprod/<int:fid>/',views.deleteprod,name="deleteprod"),
    path('updateprod/<int:fid>/',views.updateprod,name="updateprod"),

    
    ]