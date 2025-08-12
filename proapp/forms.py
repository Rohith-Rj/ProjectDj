from django import forms
from .models import * 
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User

class ContactForm(forms.Form):      #Creating django form
    name = forms.CharField(label="Your Name", max_length=100)
    email = forms.EmailField(label="Enter Email")
    enquiry = forms.CharField(label="Enquery", widget=forms.Textarea)       #To create a text area

class ProductForm(forms.ModelForm):     #Creating Model Form
    class Meta:
        model = Product                 #specify which model to be created
        fields = ['name','description','quantity','image','documents']

class RegisterForm(UserCreationForm):       #Creating UserForm(it has extra features and validations like password validation compared to model form)
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'username', 'email']   #password field is automatically set by UserForm

class UserForm(AuthenticationForm):         #for form validation(Authentication)
    class Meta:
        model = User
        fields = ['username', 'password']


