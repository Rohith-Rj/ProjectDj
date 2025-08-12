from django.shortcuts import render, redirect
from .forms import *        #importing forms.py
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404

def home(request):     # Create your views here(for home.html).
    return render(request, "home.html")  

def base(request):     # Create your views here(base.html).
    return render(request, "base.html")  

def contact(request):     # Create your views here(contact.html).
    return render(request, "contact.html")  

@login_required         #Decorated (need login to get into this function, Optional)
def cont(request):        # Create your views here(cont.html).
    form = ContactForm()
    return render(request, "cont.html",{'form':form})       #To pass the data of form in Form.py to cont.html

def products(request):     # Create your views here(product.html).
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)    #To transfer data and files(images,docs etc) from form to database
        if form.is_valid():
            form.save()                     #saving the data from form to model
            return redirect('home')         #Redirecting to home function after data tranferred
    else:
        form = ProductForm()
    return render(request, "products.html", {'form':form})   ##To pass the data of form in Form.py to products.html

def register(request):          # Create your views here(Register.html).
    if request.method == 'POST':
        form = RegisterForm(request.POST)       #Getting data from Register.html and store it in form
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = RegisterForm()
    return render(request, "Register.html", {'form':form})      #To pass the data of form in Form.py to register.html

def signin(request):                #Creating View(signin.html) - dont name function as 'login', as it is a default keyword
    if request.method == 'POST':
        form = UserForm(data=request.POST)       #Getting data from signin.html and store it in form
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')        
            user = authenticate(request, username=username, password=password)      #authenticating username and password to user
            if user is not None:
                login(request, user)        #login function if validation successfull
                return redirect('home')
            else:
                form.add_error(None, "Incorrect username or password")      #printing error if validation failed
    else:
        form = UserForm()
    return render(request, "signin.html", {'form':form}) 

def signout(request):
    logout(request)
    return redirect('signin')


#CRUD
#Read
def list(request):
    items = Product.objects.all()       #getting all data from Product Model in models.py
    return render(request, 'list.html', {'item':items})     #getting values of item in list.html

#Delete
def dlt(request, pk):                       # pk is primary key
    item = get_object_or_404(Product, pk=pk)        #get_object_or_404- is a default function to get data or show error if there is no data|
    if request.method == 'POST':
        item.delete()                       #default functin for delete
        return redirect('list')
    
#Update
def edit(request, pk):                  #Getting data of the table through primary key
    itm = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=itm)      #fetching both the current data in the form and the new one also,(request.files=fetching media files)
        if form.is_valid():
            form.save()
            return redirect('list')
    else:
        form = ProductForm(instance=itm)
    return render(request, 'edit.html', {'form':form})
