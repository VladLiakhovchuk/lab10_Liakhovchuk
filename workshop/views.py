from django.shortcuts import render
from .models import Client, Car, Repair

def db_view(request):
    clients = Client.objects.all()
    cars = Car.objects.all()
    repairs = Repair.objects.all()

    return render(request, 'home.html', {
        'clients': clients,
        'cars': cars,
        'repairs': repairs
    })