from django.shortcuts import render, redirect
from django.views.generic import ListView, DetailView, CreateView
from django.views.generic.edit import UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required
from .models import Plant, Tools
from django.urls import reverse_lazy
from .form import LastWatringPlant 
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login


def signup(request):
    # 1 - when it recieves GET request: render the signup template
    # 2 - When it gets a POST request: create the user then log them in
    if request.method == 'POST':
        # Make a UserCreation form, and if it is valid save the user and log them in
        form = UserCreationForm(request.POST)
        if form.is_valid():
            # Save our user to the DB
            user = form.save()
            # Log in our user
            login(request, user)
            return redirect('home')
    form = UserCreationForm()
    return render(request, 'registration/signup.html', {'form': form})

def home(request):
    return render(request, 'home.html')

def assoc_tool(request, tool_id, plant_id):
    #add the toy_id to the cat.toys 
    Plant.objects.get(id= plant_id).tools.add(tool_id)
    return redirect('plant_detail', plant_id= plant_id)

def dessoc_tool(request, tool_id, plant_id):
    #add the toy_id to the cat.toys 
    Plant.objects.get(id= plant_id).tools.remove(tool_id)
    return redirect('plant_detail', plant_id= plant_id)

# Create your views here.
class PlantView(LoginRequiredMixin,ListView):
    model = Plant 
    template_name = 'plant_list.html'
    context_object_name = 'plants'

    def get_queryset(self):
     return Plant.objects.filter(user = self.request.user)

#class PlantDetailView(DetailView):
 #   model = Plant 
  #  template_name = 'plant_detail.html'
   # context_object_name = 'plant'

@login_required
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

    def form_valid(self, form):
        # Assign the logged in user  to the form instance
        form.instance.user = self.request.user
        return super().form_valid(form)

class UpdatePlantView(UpdateView):
    model = Plant
    fields =  ['type','watering','in_out','temperature']
    template_name = 'plant_form.html'
    success_url = reverse_lazy('plant_list')

class DeletePlantView(DeleteView):
    model = Plant
    template_name = 'confirm_delete.html'
    success_url = reverse_lazy('plant_list')