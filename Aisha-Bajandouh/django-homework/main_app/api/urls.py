from django.urls import path
from .views import PlantListAPI, CreateWatringAPI, add_tool_to_plant, remove_tool_to_plant,ToolListAPI


urlpatterns = [
    path('plants/', PlantListAPI.as_view(), name='api_plants'),
    path('plants/<int:plant_id>/add-watring', CreateWatringAPI.as_view(), name='api_add_watring'),
    path('plants/<int:plant_id>/add-tool/<int:tool_id>',add_tool_to_plant, name='api_add_tool_to_plant'),
    path('plants/<int:plant_id>/remove-tool/<int:tool_id>',remove_tool_to_plant, name='api_remove_tool_to_plant'),
    path('tools/', ToolListAPI.as_view(), name='api_tools'),
 
] 