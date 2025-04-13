from django.urls import path 
from .views import PlantView , plant_detail_view,add_plant, CreatePlantView, UpdatePlantView, DeletePlantView,assoc_tool, dessoc_tool , home, signup
urlpatterns = [
    path('', home, name='home'),
    path ('all-plants/', PlantView.as_view(), name= 'plant_list'),
    path('all-plants/<int:plant_id>/', plant_detail_view, name= 'plant_detail'),
    path ('all-plants/add', CreatePlantView.as_view(), name= 'plant_creat'),
    path('all-plants/<int:pk>/update/', UpdatePlantView.as_view(), name='plant_update'),
    path('all-plants/<int:pk>/delete', DeletePlantView.as_view(), name='plant_delete'),
    path('all-plants/<int:plant_id>/add-plant', add_plant, name='add_plant'),
    path('all-plants/<int:plant_id>/assoc-tool/<int:tool_id>', assoc_tool, name='assoc_tool'),
    path('all-plants/<int:plant_id>/dessoc_tool/<int:tool_id>',dessoc_tool, name='dessoc_tool'),
    path('accounts/signup', signup, name='signup')



    ]

