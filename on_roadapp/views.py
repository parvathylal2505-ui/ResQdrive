from django.shortcuts import render,redirect
from .models import *
from django.contrib.auth import authenticate
from django.db.models import Q
from django.contrib import messages
from .models import *

# Create your views here.
def index(request):
  return render(request,"index.html")

def custReg(request):
  msg=''
  if request.POST:
    name=request.POST['name']
    email=request.POST['email']
    phone=request.POST['phone']
    address=request.POST['address']
    password=request.POST['password']
    try:
      user=CustomUser.objects.create_user(username=email,password=password,is_active=1,usertype="Customer")
      user.save()

      cust=Customer.objects.create(name=name,email=email,phone=phone,address=address,user=user)
      cust.save()
      msg="Registration Successfull..."
      return render(request,"custReg.html",{"msg":msg})
    except:  
      msg="Username already registered... "
      return render(request,"custReg.html",{"msg":msg})
  else:
    return render(request,"custReg.html",{"msg":msg})

def mechReg(request):
  msg=''
  if request.POST:
    name=request.POST['name']
    email=request.POST['email']
    phone=request.POST['phone']
    address=request.POST['address']
    password=request.POST['password']
    lat=request.POST['l1']
    lon=request.POST['l2']
    try:
      user=CustomUser.objects.create_user(username=email,password=password,is_active=0,usertype="Mechanic")
      user.save()

      cust=Mechanic.objects.create(name=name,email=email,phone=phone,address=address,lat=lat,lon=lon,user=user)
      cust.save()
      msg="Registration Successfull..."
      return render(request,"mechReg.html",{"msg":msg})
    except:  
      msg="Username already registered... "
      return render(request,"mechReg.html",{"msg":msg})
  else:
    return render(request,"mechReg.html",{"msg":msg})

def evReg(request):
  msg=''
  if request.POST:
    station_name=request.POST['station_name'] 
    email=request.POST['email']
    location=request.POST['location']
    contact_number=request.POST['contact_number']
    licence_number=request.POST['licence_number']
    operating_hours=request.POST['operating_hours']
    charging_types=request.POST['charging_types']
    price=request.POST['price']
    image=request.FILES['image']
    password=request.POST['password']
    try:
      user=CustomUser.objects.create_user(username=email,password=password,is_active=0,usertype="Ev")
      user.save()

      cust=Station.objects.create(
            station_name=station_name,
            email=email,
            location=location,
            contact_number=contact_number,
            licence_number=licence_number,
            operating_hours=operating_hours,
            charging_types=charging_types,
            image=image,
            price=price,
            user=user)
      cust.save()
      msg="Registration Successfull..."
      return render(request,"evReg.html",{"msg":msg})
    except:  
      msg="Username already registered... "
      return render(request,"evReg.html",{"msg":msg})
  else:
    return render(request,"evReg.html",{"msg":msg})
  

def login(request):
  msg=''
  if request.POST:
    email=request.POST['email']
    password=request.POST['password']
    user=authenticate(username=email,password=password)
    if user is not None:
      if user.is_superuser:
        return redirect("/adminHome")
      elif user.usertype == "Mechanic":
        data=Mechanic.objects.get(email=email)
        request.session['id']=data.id
        return redirect("/mechHome")
      elif user.usertype == "Customer":
        data=Customer.objects.get(email=email)
        request.session['id']=data.id
        return redirect("/custHome")
      elif user.usertype == "Ev":
        data=Station.objects.get(email=email)
        request.session['id']=data.id
        return redirect("/evHome")
      else:
        return redirect("/login")
    else:
      msg="Invalid username or password.."    
      return render(request,"login.html",{"msg":msg})
  else:
    return render(request,"login.html")  
  





def adminHome(request):
  return render(request,"adminHome.html")


def adminCust(request):
  data=Customer.objects.all().order_by("-id")
  return render(request,"adminCust.html",{"data":data})


def adminMech(request):
  data=Mechanic.objects.all().order_by("-id")
  return render(request,"adminMech.html",{"data":data})

def adminEV(request):
  data=Station.objects.all().order_by("-id")
  return render(request,"adminEV.html",{"data":data})


def adminBookings(request):
  bok=Bookings.objects.all().order_by("-id")
  return render(request,"adminBookings.html",{"bok":bok})

def adminEvBookings(request):
  bok=EvBooking.objects.all().order_by("-id")
  return render(request,"adminEvBookings.html",{"bok":bok})



def adminApproveMech(requset):
  id=requset.GET['id']
  status=requset.GET['status']
  data=CustomUser.objects.get(id=id)
  data.is_active=status
  data.save()
  return redirect("/adminMech")


def adminApproveCust(requset):
  id=requset.GET['id']
  status=requset.GET['status']
  data=CustomUser.objects.get(id=id)
  data.is_active=status
  data.save()
  return redirect("/adminCust")



def adminApproveEv(requset):
  id=requset.GET['id']
  status=requset.GET['status']
  data=CustomUser.objects.get(id=id)
  data.is_active=status
  data.save()
  return redirect("/adminEV")

# def adminReport(request):
#   data=Bookings.objects.filter().order_by("-id")
#   return render(request,"adminReport.html",{"data":data})

# def adminEvReport(request):
#   data=EvBooking.objects.filter().order_by("-id")
#   return render(request,"adminEvReport.html",{"data":data})

def adminFeedback(request):
  feed=Feedback.objects.filter().order_by("-id")
  return render(request,"adminFeedback.html",{"feed":feed})

def adminEvFeedbacks(request):
  feed=EvFeedback.objects.filter().order_by("-id")
  return render(request,"adminEvFeedbacks.html",{"feed":feed})





def custHome(request):
  
  return render(request,"custHome.html")

# def custFindMech(request):
#   uid=request.session['id']
#   cust=Customer.objects.get(id=uid)

#   data=''
#   bokid=''

#   if request.POST:
#     lat=request.POST['lat']
#     lon=request.POST['lon']
#     if Bookings.objects.filter(customer__id=uid,status="Pending").exists():
#       bok=Bookings.objects.get(customer__id=uid,status="Pending")
#       bok.lat=lat
#       bok.lon=lon
#       bok.save()
#     else:
#       bok=Bookings.objects.create(customer = cust, lat = lat , lon = lon )  
#       bok.save()
#     bokid = bok.id
#     l11 = str(float(lat) + 0.05)
#     l12 = str(float(lat)-0.05)
#     l21 = str(float(lon)+0.05)
#     l22 = str(float(lon)-0.05)
#     data = Mechanic.objects.filter(
#         (Q(lon__gte=l22, lat__gte=l12) | Q(lon__lte=l21, lat__lte=l11)) & Q(user__is_active=1)).order_by("-id")
    
#   return render(request,"custFindMech.html",{"data":data,"bokid":bokid})







from django.shortcuts import render
from django.db.models import Q
from .models import Customer, Bookings, Mechanic

def custFindMech(request):
    # Get current customer from session
    uid = request.session.get('id')
    if not uid:
        return render(request, "custFindMech.html", {"data": [], "bokid": ''})

    try:
        cust = Customer.objects.get(id=uid)
    except Customer.DoesNotExist:
        return render(request, "custFindMech.html", {"data": [], "bokid": ''})

    data = []
    bokid = ''

    # data=Mechanic.objects.filter(user__is_active = True).order_by("-id")

    if request.method == 'POST':
        # Get latitude and longitude from POST data
        try:
            lat = float(request.POST.get('lat'))
            lon = float(request.POST.get('lon'))
        except (TypeError, ValueError):
            lat = lon = None

        if lat is not None and lon is not None:
            # Check if a pending booking exists for this customer
            bok = Bookings.objects.filter(customer=cust, status="Pending").first()
            if bok:
                # Update existing booking
                bok.lat = lat
                bok.lon = lon
                bok.save()
            else:
                # Create new booking
                bok = Bookings.objects.create(customer=cust, lat=lat, lon=lon)
                bok.save()

            bokid = bok.id

            # Calculate bounding box (~5.5 km)
            lon_min = lon - 0.5
            lat_max = lat + 0.5
            lat_min = lat - 0.5
            lon_max = lon + 0.5

            # Get mechanics within bounding box and active
            data = Mechanic.objects.filter(
                lat__gte=lat_min,
                lat__lte=lat_max,
                lon__gte=lon_min,
                lon__lte=lon_max,
                user__is_active=1
            ).order_by("-id")

    return render(request, "custFindMech.html", {"data": data, "bokid": bokid})



















def custDesc(request):
  uid=request.session['id']

  bid=request.GET['id']
  bokid=request.GET['bokid']
  # review=request.GET['review']
  msg=''
  bok=Bookings.objects.get(id=bokid)
  mech=Mechanic.objects.get(id=bid)
  bok.mechanic=mech
  # bok.review=review
  bok.save()
  # return redirect("/custBookings")

  if request.POST:
    msg="Booking Successfull.."
    desc=request.POST['desc']
    bok.desc=desc
    bok.save()
    return redirect("/custBookings")
  return render(request,"custDesc.html",{"msg":msg})

def custBookings(request):
  uid=request.session['id']
  # msg=''
  # if msg in request.GET:
    # msg="Booking Successfull.."
  feedbacks=Feedback.objects.filter(booking__customer__id=uid).order_by("-id")
  data=Bookings.objects.filter(customer__id=uid).order_by("-id")
  
  return render(request,"custBookings.html",{"data":data})


def custAddReview(request):
  uid=request.session['id']
  bid=request.GET['bid']
  bok=Bookings.objects.get(id=bid)
  msg=''
  
  if request.POST:
    feedback=request.POST['feedback']
    feed=Feedback.objects.create(feedback=feedback,booking=bok)
    feed.save()
    bok.review=1
    bok.save()
    return redirect("/custBookings")

  return render(request,"custAddReview.html")



def custMakePayment(request):
  id=request.GET['id']
  bok=Bookings.objects.get(id=id)
  rate=bok.rate
  
  if request.POST:
    status="Payment Completed"
    bok.status=status
    bok.save()
    return redirect("/custBookings")
  
  return render(request,"custMakePayment.html",{"rate":rate})


def custEv(request):
  data=Station.objects.filter(user__is_active=True).order_by("-id")
  return render(request,"custEv.html",{"data":data})

from datetime import datetime, time

def custbookStation(request):
    user_id =request.session['id']
    user = Customer.objects.get(id=user_id)

    station_id = request.GET['id']
    station = Station.objects.get(id=station_id)
    if request.method == "POST":
        

        # station_id = request.POST['station_id']
        # station = Station.objects.get(id=station_id)

        date = request.POST['date']

        start_time = request.POST['start_time']
        end_time = request.POST['end_time']

        start_time_obj = datetime.strptime(start_time, "%H:%M").time()
        end_time_obj = datetime.strptime(end_time, "%H:%M").time()

        
        conflicting_bookings = EvBooking.objects.filter(
            station=station,
            date=date,
            start_time__lt=end_time_obj,
            end_time__gt=start_time_obj
        )

        if conflicting_bookings.exists():
            messages.error(request, "This station is already booked for the selected time slot.")
            return redirect('userviewStation')

        booking = EvBooking.objects.create(
            user=user,
            station=station,
            date=date,
            start_time=start_time_obj,
            end_time=end_time_obj
        )
        booking.save()
        messages.success(request, "Booking successful!")
        return redirect('/custEv')

    stations = station.station_name
    return render(request, 'custbookStation.html', {'stations': stations})


def custEvBookings(request):
    user_id = request.session['id']
    data = EvBooking.objects.filter(user_id=user_id).order_by("-id")

    return render(request, 'custEvBookings.html', {'data': data})


def custEVpayment(request):
    id=request.GET['id']
    book=EvBooking.objects.get(id=id)
    rate=book.station.price
    if request.method == "POST":
        booking = EvBooking.objects.get(id=id)
        payment = Payment.objects.create(booking=booking, status="PAID")
        payment.save()
        messages.success(request, "Payment Successful!")
        return redirect('/custEvBookings')
    
    booking = EvBooking.objects.get(id=id)
    return render(request, 'custEVpayment.html', {'booking': booking,"rate":rate})

def custEvFeedback(request):
  bid=request.GET['id']
  bok=EvBooking.objects.get(id=bid)
  print(bok)
  msg=''
  
  if request.POST:
    feedback=request.POST['feedback']
    feed=EvFeedback.objects.create(feedback=feedback,booking=bok)
    feed.booking.status="Feedback Completed"
    feed.save()
    feed.booking.save()
    # print(bok.status,"################################################")
    # bok.save()
    messages.info(request,"Feedback Added...")
    return redirect("/custEvBookings")

  return render(request,"custEvFeedback.html")



def mechHome(request):
  return render(request,"mechHome.html")



def mechViewReq(request):
  id=request.session['id']

  bok=Bookings.objects.filter(mechanic__id=id,status="Pending")

  return render(request,"mechViewReq.html",{"bok":bok})


def mechApproveReq(request):
  id=request.GET['id']
  status=request.GET['status']
  bok=Bookings.objects.get(id=id)
  if status == "Approved":
    bok.status="Approved"
    bok.save()
    return redirect("/mechViewBok")
  else:
    bok.status="Rejected"
    bok.save()
    return redirect("/mechViewReq")
    return render(request,"mechApproveReq.html")


  

def mechViewBok(request):
  id=request.session['id']
  bok=Bookings.objects.filter(Q(mechanic__id=id) & (Q(status="Approved") | Q(status="Completed") | Q(status="Payment_Pending") |Q(status="Payment Completed")) ).order_by("-id")
  return render(request,"mechViewBok.html",{"bok":bok})


def mechCompleted(request):
  id=request.GET['id']
  status=request.GET['status']
  bok=Bookings.objects.get(id=id)
  if status == "Completed":
    bok.status=status
    bok.save()
    return redirect("/mechViewBok")
  elif status == "Payment_Pending":
    bok.status=status
    bok.save()
    return redirect(f"/mechAddPay?id={id}")  

 
    
  

def mechAddPay(request):
  id=request.GET['id']
  bok=Bookings.objects.get(id=id)
  if request.POST:
   rate=request.POST['rate']
  #  desc=request.POST['desc']
   bok.rate=rate
  #  bok.desc=desc
   bok.save()
   return redirect("/mechViewBok")
  return render(request,"mechAddPay.html")


def mechViewFeedbacks(request):
 uid=request.session['id']
 feed=Feedback.objects.filter(booking__mechanic_id=uid)
 return render(request,"mechViewFeedbacks.html",{"bok":feed})





def evHome(request):
 return render(request,"evHome.html")


def evViewBok(request):
  id=request.session['id']
  bok=Payment.objects.filter(status="PAID",booking__station_id=id).order_by("-id")
  return render(request,"evViewBok.html",{"bok":bok})


def evCompleted(request):
  id=request.GET['id']
  status=request.GET['status']
  bok=EvBooking.objects.get(id=id)
  bok.status=status
  bok.save()
  return redirect("/evViewBok")


def evViewFeedbacks(request):
 uid=request.session['id']
 feed=EvFeedback.objects.filter(booking__station_id=uid)
 return render(request,"evViewFeedbacks.html",{"bok":feed})