from django import forms
from . models import Create

class SalonForm(forms.ModelForm):
    class Meta:
        model = Create
        fields = ['first_name', 'last_name','month', 'data', 'number', 'time', 'procedure',
                  'phone']

class LoginForm(forms.Form):
    username = forms.CharField()
    password = forms.CharField(widget=forms.PasswordInput)