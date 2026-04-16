from django.shortcuts import get_object_or_404, render, redirect
from .forms import ProductForm,RegisterForm
from .models import Product
from django.contrib import messages
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login,logout
from django.contrib.auth.decorators import login_required, user_passes_test

# Create your views here.
def index(request):
  return render(request,'index.html')
# //R-read- read data from database and display in template
@login_required(login_url='login')
@user_passes_test(lambda u: u.is_staff)
def admin(request):
  products=Product.objects.all()
  return render(request,'admindashboard.html',{'products':products})
# c-create- add data to database using form
@login_required(login_url='login')
def add_product(request):
  if request.method=='POST':
    form=ProductForm(request.POST, request.FILES)
    if form.is_valid():
      form.save()
      messages.success(request,'product added successfully')
      return redirect('products')
  else:
    form=ProductForm()
  return render(request,'addproduct.html',{'form':form})
#update a product
@login_required(login_url='login')
def update_product(request,id):
  product= get_object_or_404(Product,pk=id)
  form=ProductForm()
  form=ProductForm(request.POST or None,instance=product)
  if form.is_valid():
    form.save()
    return redirect('products')

  return render(request,'addproduct.html',{'form':form})
#d-delete-remove a record from db
@login_required(login_url='login')
def delete_product(request,id):
  product=get_object_or_404(Product,pk=id)
  if request.method=='POST':
      product.delete()
      return redirect('products')
  
  return render(request,'confirm_delete.html',{'product':product})
#register a user
def register_user(request):
  if request.method=='POST':
    form=RegisterForm(request.POST)
    if form.is_valid():
      form.save() #save user to db
      messages.success(request,"User created successfully")
      return redirect('login')
  else:
      form=RegisterForm()
  return render(request, 'register.html',{'form':form})
#login a user
def login_user(request):
  if request.method=="POST":
    form=AuthenticationForm(request,data=request.POST)
    if form.is_valid():
      user=form.get_user()
      login(request,user)
      if user.is_staff:
        return redirect('products')
      else:
        return redirect('user')
  else:
      form=AuthenticationForm()
  return render(request,'login.html',{'form':form})
#logout a user
def logout_user(request):
  logout(request)
  return redirect('login')
#user dashboard
@login_required(login_url='login')
def user_dashboard(request):
  products=Product.objects.all()
  return render(request,'user/user_dashboard.html',{'products':products})

