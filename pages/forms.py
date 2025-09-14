from django import forms
from .models import to_do 

class to_doForm(forms.ModelForm):
    class Meta:
        model = to_do
        fields = ["name", "time", "location"]  
