"""
URL configuration for on_road2 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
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
from on_roadapp import views


urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.index),
    path('custReg',views.custReg),
    path('mechReg',views.mechReg),
    path('evReg',views.evReg),
    path('login',views.login),
 

    path('adminHome',views.adminHome),
    path('adminCust',views.adminCust),
    path('adminMech',views.adminMech),
    path('adminEV',views.adminEV),
    path('adminApproveEv',views.adminApproveEv),
    path('adminBookings',views.adminBookings),
    path('adminApproveMech',views.adminApproveMech),
    path('adminApproveCust',views.adminApproveCust),
    # path('adminReport',views.adminReport),
    # path('adminEvReport',views.adminEvReport),
    path('adminFeedback',views.adminFeedback),
    path('adminEvBookings',views.adminEvBookings),
    path('adminEvFeedbacks',views.adminEvFeedbacks),


    




    path('custHome',views.custHome),
    path('custFindMech',views.custFindMech),
    # path('custBookMech',views.custBookMech),
    path('custBookings',views.custBookings),
    path('custAddReview',views.custAddReview),
    path('custDesc',views.custDesc),
    path('custMakePayment',views.custMakePayment),
    path('custEv',views.custEv),
    path('custbookStation',views.custbookStation),
    path('custEvBookings',views.custEvBookings),
    path('custEVpayment',views.custEVpayment),
    path('custEvFeedback',views.custEvFeedback),






    path('mechHome',views.mechHome),
    path('mechViewReq',views.mechViewReq),
    path('mechApproveReq',views.mechApproveReq),
    path('mechViewBok',views.mechViewBok),
    path('mechCompleted',views.mechCompleted),
    path('mechAddPay',views.mechAddPay),
    path('mechViewFeedbacks',views.mechViewFeedbacks),





    path('evHome',views.evHome),
    path('evViewBok',views.evViewBok),
    path('evCompleted',views.evCompleted),
    path('evViewFeedbacks',views.evViewFeedbacks),
 
   



]

