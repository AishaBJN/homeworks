from rest_framework import serializers
from main_app.models import Plant, Tools, LastWatring


class PlantSerializers(serializers.ModelSerializer):
    tools = serializers.PrimaryKeyRelatedField(
        many= True,
        queryset = Tools.objects.all(),
        allow_empty = True,
        required = False
    )
    class Meta:
          model = Plant
          fields = '__all__'

class WatringSerializer(serializers.ModelSerializer):
    class Meta:
        model = LastWatring
        fields = '__all__'


class ToolSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tools
        fields = '__all__'