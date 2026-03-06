from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from .models import Product
import razorpay

def register(request):

    if request.method == "POST":

        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']

        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        return redirect('/login/')

    return render(request,'register.html')


def user_login(request):

    if request.method == "POST":

        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(username=username,password=password)

        if user:
            login(request,user)
            return redirect('/')

    return render(request,'login.html')


def home(request):

    products = Product.objects.all()

    return render(request,'home.html',{'products':products})


def product_detail(request,id):

    product = Product.objects.get(id=id)

    return render(request,'product_detail.html',{'product':product})


def add_to_cart(request,id):

    cart = request.session.get('cart',{})

    cart[str(id)] = cart.get(str(id),0) + 1

    request.session['cart'] = cart

    return redirect('cart')


def cart(request):

    cart = request.session.get('cart',{})

    products = Product.objects.filter(id__in=cart.keys())

    return render(request,'cart.html',{'products':products,'cart':cart})


def checkout(request):

    return render(request,'checkout.html')


def payment(request):

    client = razorpay.Client(auth=("rzp_test_SNVBiJ2uhYTMpv","NXTG7LDTbExCqwy2yi6jCj9S"))

    order_amount = 50000

    payment = client.order.create({

    'amount':order_amount,

    'currency':'INR',

    'payment_capture':'1'

    })

    return render(request,'payment.html',{'payment':payment})


def success(request):

    return render(request,'success.html')

def logout(request):

    logout(request)

    return render(request,'logout.html') 