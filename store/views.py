from django.contrib import admin
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.shortcuts import redirect, render

from store.models import *

from .models import Product

# Create your views here.

def home(request):
    return render(request,'index.html')

def catalogue(request):
    products = Product.objects.all()
    return render(request,'catjk.html', {'products':products})

def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request,user)
            return redirect('home')
    else:
        initial_data = {'username':'', 'password1':'', 'password2':''}
        form = UserCreationForm(initial = initial_data)
    return render(request, 'auth/register.html',{'form' :form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request,user)
            return redirect('home')
    else:
        initial_data = {'username':'', 'password':''}
        form = AuthenticationForm(initial = initial_data)
    return render(request, 'auth/login.html',{'form' :form})

def dashboard_view(request):
    return render(request, 'dashboard.html')

def logout_view(request):
    logout(request)
    return render(request,'index.html')


def home_view(request):
    return render(request,'home.html')

def cat_view(request):
    products = Product.objects.all()
    return render(request,'usercat.html',{'products':products})

def admin_view(request):
    return redirect(request,'/admin/')

def product_view(request,pk):
    product = Product.objects.get(id=pk)
    return render(request, 'product.html', {'product':product})

def place_order(request,ab):
    product = Product.objects.get(id=ab)

    o=Order()
    if request.method == 'POST':
        o.name = request.POST.get('name')
        o.qty = request.POST.get('qty')
        o.email = request.POST.get('email')
        o.contact = request.POST.get('contact')
        o.address = request.POST.get('address')
        o.country = request.POST.get('country')
        o.state = request.POST.get('state')
        o.city = request.POST.get('city')
        o.pin = request.POST.get('pin')
        o.book = request.POST.get('book')
        o.save()
        return render(request, 'orderdone.html')



    return render(request, 'placeorder.html', {'product':product})

def order_done(request):
    return render(request, 'orderdone.html')