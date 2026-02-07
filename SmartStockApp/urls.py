"""
URL configuration for SmartStock project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from .views import *

urlpatterns = [
    ####   admin#
path('',LoginView.as_view(),name='Login'),
path('viewhomepage',viewhomepage.as_view(),name='viewhomepage'),
path('VerifyManufactureCompany',VerifyManufactureCompany.as_view(),name='VerifyManufactur'),
path('Viewuser',ViewUsers.as_view(),name='Viewuser'),
path('complaintreplay',Viewcomplaintssendreply.as_view(),name='complaintreplay'),
path('viwefeedback',viewfeedback.as_view(),name='viwefeedback'),
path('Approvemanufacture/<int:login_id>/',ApproveManufacture.as_view(),name="Approvemanufacture"),
path('Rejectmanufacture/<int:login_id>/',CompanyManufacture.as_view(),name="Rejectmanufacture"),
path('manufact_reg',ManufacterReg.as_view(),name='ManufacterReg'),
path('viewproduct',ViewProduct.as_view(),name='ViewProduct'),
path('manufact_homepage',Manufacture_Homepage.as_view(),name='manufact_homepage'),
path('Add_Product',AddProduct.as_view(),name='AddProduct'),
path('View_Shopreq',ViewShopReq.as_view(),name="View_Shopreq"),
path('AcceptProdReq/<int:id>/',AcceptProdReq.as_view(),name="AcceptProdReq"),
path('RejectProdReq/<int:id>/',RejectProdReq.as_view(),name="RejectProdReq"),
path('ViewManager',ViewManager.as_view(),name='ViewManager'),
path('AddManager',AddManager.as_view(),name='AddManager'),
path('ManagerHomepage',ManagerHomepage.as_view(),name='ManagerHomepage'),
path('ManagerViewProd',ManagerViewProd.as_view(),name='ManagerViewproduct'),
path('ReqProd',ReqProd.as_view(),name='ReqProd'),
path('ViewStock',ViewStock.as_view(),name='Viewstock'),
path('UpdatePrice/<int:id>/',UpdatePrice.as_view(),name="UpdatePrice"),
path('user_reg',UserReg.as_view(),name='UserReg'),
path('user_homepage',UserHomepage.as_view(),name='user_homepage'),
path('viewuserproduct',viewuserproduct.as_view(),name='viewuserproduct'),
path('PlaceOrder/<int:id>/',UserPlaceOrder.as_view(),name='UserPlaceOrder'),
path('viewuserorderhistory',UserOrderHistory.as_view(),name='UserOrderHistory'),
# path('ViewRequests',ViewRequests.as_view(),name='ReqProd'),
]