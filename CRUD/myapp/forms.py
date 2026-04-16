from django import forms
from . models import Product
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
class ProductForm(forms.ModelForm):
    class Meta:
        model=Product
        fields=['name','price','description','image']
        # fields='__all'
        widgets={'name':forms.TextInput(attrs={'class':'form-control','placeholder': 'Enter product name'}),
                 'price':forms.NumberInput(attrs={'class':'form-control','placeholder': 'Price in ksh'}),
                 'description':forms.Textarea(attrs={'class':'form-control','placeholder': 'Enter description','rows':3}),
                 'image':forms.FileInput(attrs={'class':'form-control'}),
                 }
        
class RegisterForm(UserCreationForm):
    class Meta:
        model=User
        fields=['username','email','password1','password2']

