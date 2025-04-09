from django.forms import ModelForm
from .models import LastWatring

class LastWatringPlant(ModelForm):
    class Meta:
        model = LastWatring
        fields = ['date']