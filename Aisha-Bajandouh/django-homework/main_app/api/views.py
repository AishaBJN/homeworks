from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework_simplejwt.tokens import RefreshToken
from main_app.models import Plant , Tools
from .serializers import PlantSerializers, WatringSerializer, ToolSerializer
from django.shortcuts import get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError


class SignUpView(APIView):
    permission_classes=[AllowAny]
    #when we recieve a POST reqiest with username, email, passwoed. Create a new user 
    def post(self, request):
        #using .get will not error if there's no username
    
        username = request.data.get('username')
        email = request.data.get('email')
        password = request.data.get('password')

        try: 
            validate_password(password)
       
        except ValidationError as err:
            return Response({'error': err.message}, status=400)
        # actually create the user 
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        # create an access and refresh token for the user and send this in a response 
        tokens= RefreshToken.for_user(user)
        return Response(
            {
                "refresh": str(tokens),
                "access": str(tokens.access_token)
            },
            status=201
        )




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
@permission_classes([IsAuthenticated])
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
@permission_classes([IsAuthenticated])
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
    permission_classes = [IsAuthenticated]


    def get(self, request):
     plants = Plant.objects.filter(user=request.user)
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

