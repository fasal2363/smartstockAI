

from django.forms import ModelForm

from .models import *


class manufactureForm(ModelForm):
    class Meta:
        model=ManufacturingCompanyTable
        fields=['name','phone','address','image']

class ProductForm(ModelForm):
    class Meta:
        model=ProductTable
        fields=['productname','price','quantity','discription','image','MANUFACTUREID']

class ManagerForm(ModelForm):
    class Meta:
        model=ManagerTable
        fields=['name','phone','age','gender','qualification','cv']


class UserForm(ModelForm):
    class Meta:
        model=UserTable
        fields='__all__'