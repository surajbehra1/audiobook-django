from django import forms
from .models import Audiobook

class AudiobookForm(forms.ModelForm):
    class Meta:
        model = Audiobook
        fields = ['pdf', 'sleep_time']
