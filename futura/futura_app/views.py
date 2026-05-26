from django.shortcuts import render, redirect

from futura_app.forms import ProductForm
from futura_app.models import Product


# Create your views here.
def index(request):
    return render(request,'demo.html')
def product_add(request):
    form=ProductForm()
    return render(request,'product_add.html',{'form':form})

def product_add(request):
    form=ProductForm()
    if request.method== 'POST':
        form=ProductForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('function1')
    return render(request,'product_add.html',{'form':form})



def product_read(request):
    data=Product.objects.all()
    return render(request,'product_read.html',{'data':data})