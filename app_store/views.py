from django.http import HttpResponse
from django.shortcuts import render

def index(request):
    return render(request, 'index.html')

def item_details(request):
    return render(request, 'item_details.html')

def cart(request):
    return render(request, 'cart.html')