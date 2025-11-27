from django.shortcuts import render, HttpResponse, redirect, get_object_or_404
from .models import Product, Contact_Query
from django.core.paginator import Paginator
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.db.models import Q

# Create your views here.

def home(request):
  product_info = Product.objects.all()
  print(product_info)
  # return HttpResponse ('Home Page')
  return render (request, 'test1/home.html', {'product_info':product_info})

def contact(request):
  # return HttpResponse ('Contact Page')
  if request.method == 'GET':
   return render (request, 'test1/contact.html')
  else:
    a = request.POST.get('name')
    b = request.POST.get('email')
    c = request.POST.get('subject')
    d = request.POST.get('message')
    new_data = Contact_Query( name = a, email = b, subject = c, message = d )
    new_data.save()
    return render (request, 'test1/contact.html', { 'x': 'Message sent successfully!'} )
  
def cover(request):
  return render (request, 'test1/cover.html')

@login_required(login_url = "loginuser")
def product(request):
  product_list = Product.objects.all()
  paginator = Paginator(product_list, 3)
  page_number = request.GET.get("page")
  page_obj = paginator.get_page(page_number)
  return render (request, 'test1/product.html', {"page_obj": page_obj})

def findproduct(request):
  if request.method == 'POST':
    x = request.POST.get('prod_search')
    mydata = Product.objects.filter(Q(product_name__icontains = x) | Q(product_category__icontains = x) | Q(product_id__icontains = x ))
    if mydata:
     return render (request, 'test1/home.html', {'product_info':mydata})
    else:
      return render (request, 'test1/home.html', {'warning': "No records!"})

def loginuser(request):
  if request.method == 'GET':
   return render (request, 'test1/loginuser.html', { 'form': AuthenticationForm()})
  else:
    a = request.POST.get('username')
    b = request.POST.get('password')
    user = authenticate(request, username = a, password = b)
    if user is None:
      return render(request, 'test1/loginuser.html', {'form': AuthenticationForm(), 'error': "Invalid Credentials! Unable to Login!"})
    else:
      login(request, user)
      return redirect('cover')

def logoutuser(request):
    logout(request)
    return redirect('cover')    

def signupuser(request):
  if request.method == 'GET':
   return render (request, 'test1/signupuser.html', { 'form': UserCreationForm()})
  else:
    a = request.POST.get('username')
    b = request.POST.get('password1')
    c = request.POST.get('password2')
    if b == c:
      if (User.objects.filter(username = a)):
        return render (request, 'test1/signupuser.html', {'form': UserCreationForm(), 'error': "Username already exists! Try Again!"})
      else:
        user = User.objects.create_user(username = a, password = b)
        user.save()
        login(request, user)
        return redirect('cover')
    else:
      return render (request, 'test1/signupuser.html', { 'form': UserCreationForm(), 'error': "Password Confirmation failed! Try Again!"})

def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'test1/product_detail.html', {'product': product})