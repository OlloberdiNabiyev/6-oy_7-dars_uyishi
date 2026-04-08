from django.shortcuts import render
from .models import *


def home(request):
    brands = Brand.objects.all()
    cars = Car.objects.all()

    context = {
        'brands':brands,
        'cars':cars

    }

    return render(request,'index.html',context)

def car_detail(request,id):
    car = Car.objects.get(id=id)

    context = {
        'car':car
    }

    return render(request,'car_detail.html',context)

def filter_car(request,brand_id):
    brands = Brand.objects.all()
    cars = Car.objects.filter(brand_id=brand_id)

    context = {
        'brands':brands,
        'cars':cars
    }

    return render(request,'index.html',context)
