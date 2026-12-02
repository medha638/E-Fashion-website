
from django.contrib import admin
from ecloth import views
from django.urls import path,include


urlpatterns =[
    path('',views.home),
    path('register/',views.regview),
    path('contact/', views.contact),
    path('forgot/', views.forgotpassword),
    path('logout/', views.logout),
    path('user/', views.user),
    path('login/', views.login),
    path('adminhome/', views.adminhome),
    path('adminviewcustomer/', views.adminviewcustomer),
    path('user/', views.userhome),
    path('uservieworder/', views.uservieworder),
    path('adminaddproduct/', views.addproduct),
    path('adminviewproduct/', views.adminviewproduct),
    path('userhome/', views.userhome),
    path('viewcart/', views.viewcart),
    path('myorders/', views.myorders),
    path('adminapprovedorders/', views.adminapprovedorders),
    path('adminrejectedorders/', views.adminrejectedorders),
    path('admindeliveredorders/', views.admindeliveredorders),
    path('customeraddress/', views.customeraddress),







]

