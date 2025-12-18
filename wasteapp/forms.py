from django import forms
from .models import WasteBin

class WasteBinForm(forms.ModelForm):
    class Meta:
        model = WasteBin
        fields = ['bin_id', 'location', 'fill_level']
        widgets = {
            'fill_level': forms.NumberInput(attrs={'min':0,'max':100})
        }

class UpdateFillForm(forms.ModelForm):
    class Meta:
        model = WasteBin
        fields = ['fill_level']
        widgets = {
            'fill_level': forms.NumberInput(attrs={'min':0,'max':100})
        }
