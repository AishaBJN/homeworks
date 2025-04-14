from django.urls import path
from .views import PlantListAPI


urlpatterns = [
    path('plants/', PlantListAPI.as_view(), name='api_plants')

  
] 