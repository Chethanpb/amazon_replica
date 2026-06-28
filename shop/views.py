from django.shortcuts import render
from django.http import HttpResponse
from .models import  product
from math import ceil


# def index(request):
#     return HttpResponse("index shop")
def contact(request):
    return HttpResponse("you are in contact page")
def tracker(request):
    return HttpResponse("you are in tracker page")
def search(request):
    return HttpResponse("you are in search page")
def productview(request):
    return HttpResponse("you are in productview  page")
def checkout(request):
    return HttpResponse("you are in checkout  page")
def index(request):
    products=product.objects.all()
    n=len(products)
    nSlides=(n//4) + ceil((n/4)-(n//4))
    # params={'product':products,'no_of_slides':nSlides,'range':range(1,nSlides)}
    allprods=[[products,range(1,nSlides),nSlides],
                [products,range(1,nSlides),nSlides]
                ]
    params={'allprods':allprods}
    return render(request, 'shop/index.html',params)
def about(request):
    return render(request, 'shop/about.html')