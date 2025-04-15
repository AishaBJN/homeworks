from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view
from main_app.models import Plant , Tools
from .serializers import PlantSerializers, WatringSerializer, ToolSerializer
from django.shortcuts import get_object_or_404


class ToolListAPI(APIView):
    def get(self, request):
        tool = Tools.objects.all()
        serializer = ToolSerializer(tool, many= True)#many= true will make sure we get an array
        return Response(serializer.data)
    
    def post(self, request):
        serializer = ToolSerializer(data= request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



@api_view(['POST'])
def add_tool_to_plant(request, plant_id, tool_id):
    try:
        plant = Plant.objects.get(pk=plant_id)
        tool = Tools.objects.get(pk=tool_id)
        #add the toy to the cat 
        plant.tools.add(tool)
        return Response({'message':'Tool was Added!'}, status=200)
    except Plant.DoesNotExist:
        return Response({"error": "The Plant Dose Not Exist"}, status=404)
    except Tools.DoesNotExist:
         return Response({"error": "The Tool Dose Not Exist"}, status=404)
    except:
        return Response({"error": "Something went wrong"}, status=500)
    

@api_view(['POST'])
def remove_tool_to_plant(request, plant_id, tool_id):
    try:
        plant = Plant.objects.get(pk=plant_id)
        tool = Tools.objects.get(pk=tool_id)
        #add the toy to the cat 
        plant.tools.remove(tool)
        return Response({'message':'Tool was Removed'}, status=200)
    except Plant.DoesNotExist:
        return Response({"error": "The Plant Dose Not Exist"}, status=404)
    except Tools.DoesNotExist:
         return Response({"error": "The Tool Dose Not Exist"}, status=404)
    except:
        return Response({"error": "Something went wrong"}, status=500)






class PlantListAPI(APIView):
    def get(self, request):
     plants = Plant.objects.all()
     serializer = PlantSerializers(plants, many= True )
     return Response(serializer.data)
    

    def post(self, request):
        serializer = PlantSerializers(data= request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CreateWatringAPI(APIView):
    def post(self, request, plant_id):
        #cats will be the object passed into our cat_id or it will raise a 404 if it dose not exist 
        plant = get_object_or_404(Plant, pk=plant_id)
        #Get hold of the JSON data that has come in on the POST request 
        data = request.data.copy() 
        data['plant'] = plant.id 

        serializer = WatringSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

