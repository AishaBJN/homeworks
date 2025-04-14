from rest_framework import serializers
from main_app.models import Plant, Tools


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