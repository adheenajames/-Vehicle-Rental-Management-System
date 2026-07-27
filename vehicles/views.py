from django.shortcuts import render, redirect
from .models import Vehicle

def home(request):
    return render(request, 'home.html')


def add_vehicle(request):
    if request.method == "POST":

        model_name = request.POST.get("model_name")
        registration_number = request.POST.get("registration_number")
        vehicle_type = request.POST.get("vehicle_type")
        rent_per_day = request.POST.get("rent_per_day")

        Vehicle.objects.create(
            model_name=model_name,
            registration_number=registration_number,
            vehicle_type=vehicle_type,
            rent_per_day=rent_per_day
        )

        return redirect('view_vehicle')

    return render(request, 'add_vehicle.html')


def view_vehicle(request):
    vehicles = Vehicle.objects.all()
    return render(request, 'view_vehicle.html', {'vehicles': vehicles})


def edit_vehicle(request, id):

    vehicle = Vehicle.objects.get(id=id)

    if request.method == "POST":

        vehicle.model_name = request.POST.get("model_name")
        vehicle.registration_number = request.POST.get("registration_number")
        vehicle.vehicle_type = request.POST.get("vehicle_type")
        vehicle.rent_per_day = request.POST.get("rent_per_day")

        vehicle.save()

        return redirect('view_vehicle')

    return render(request, 'edit_vehicle.html', {'vehicle': vehicle})


def delete_vehicle(request, id):

    vehicle = Vehicle.objects.get(id=id)

    vehicle.delete()

    return redirect('view_vehicle')