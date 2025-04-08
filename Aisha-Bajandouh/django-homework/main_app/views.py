from django.shortcuts import render
from django.views.generic import ListView, DetailView, CreateView
from django.views.generic.edit import UpdateView, DeleteView
from .models import Plant 
from django.urls import reverse_lazy

# Create your views here.
class PlantView(ListView):
    model = Plant 
    template_name = 'plant_list.html'
    context_object_name = 'plants'

class PlantDetailView(DetailView):
    model = Plant 
    template_name = 'plant_detail.html'
    context_object_name = 'plant'

class CreatePlantView(CreateView):
    model = Plant 
    fields = ['type','watering','last_watring','temperature']
    template_name = 'plant_form.html'
    success_url = reverse_lazy('plant_list')

class UpdatePlantView(UpdateView):
    model = Plant
    fields =  ['type','watering','last_watring','temperature']
    template_name = 'plant_form.html'
    success_url = reverse_lazy('plant_list')

class DeletePlantView(DeleteView):
    model = Plant
    template_name = 'confirm_delete.html'
    success_url = reverse_lazy('plant_list')