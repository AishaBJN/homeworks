from django.shortcuts import render, redirect
from django.views.generic import ListView, DetailView, CreateView
from django.views.generic.edit import UpdateView, DeleteView
from .models import Plant, Tools
from django.urls import reverse_lazy
from .form import LastWatringPlant 

def assoc_tool(request, tool_id, plant_id):
    #add the toy_id to the cat.toys 
    Plant.objects.get(id= plant_id).tools.add(tool_id)
    return redirect('plant_detail', plant_id= plant_id)

def dessoc_tool(request, tool_id, plant_id):
    #add the toy_id to the cat.toys 
    Plant.objects.get(id= plant_id).tools.remove(tool_id)
    return redirect('plant_detail', plant_id= plant_id)

# Create your views here.
class PlantView(ListView):
    model = Plant 
    template_name = 'plant_list.html'
    context_object_name = 'plants'

#class PlantDetailView(DetailView):
 #   model = Plant 
  #  template_name = 'plant_detail.html'
   # context_object_name = 'plant'


def plant_detail_view(request, plant_id): #cat_id is whatever we put in the params in urls.py
    plant = Plant.objects.get(id=plant_id)
    last_watring_form = LastWatringPlant()

    tools_plant_dose_not_have = Tools.objects.exclude(id__in = plant.tools.all().values_list('id'))

    return render(request, 'plant_detail.html', {
        # The context sends the data to the template
        'plant': plant,
        'last_watring_form': last_watring_form,
        'tools_plant_dose_not_have' :  tools_plant_dose_not_have
    })

def add_plant(request, plant_id):
    form = LastWatringPlant(request.POST)
    # make a new feeding form object
    # Put the cat ID on it
    # Save the feeding to the Database
    if form.is_valid():
        new_plant = form.save(commit=False)
        new_plant.plant_id = plant_id
        new_plant.save()
    return redirect('plant_detail', plant_id = plant_id)




class CreatePlantView(CreateView):
    model = Plant 
    fields = ['type','watering','in_out','temperature']
    template_name = 'plant_form.html'
    success_url = reverse_lazy('plant_list')

class UpdatePlantView(UpdateView):
    model = Plant
    fields =  ['type','watering','in_out','temperature']
    template_name = 'plant_form.html'
    success_url = reverse_lazy('plant_list')

class DeletePlantView(DeleteView):
    model = Plant
    template_name = 'confirm_delete.html'
    success_url = reverse_lazy('plant_list')