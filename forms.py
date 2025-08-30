from django import forms
from .models import Form

#class LoginForm(forms.Form):
    #name = forms.CharField(max_length=100, label='Name')
   # password = forms.CharField(widget=forms.PasswordInput, label='Password')

class LoginForm(forms.ModelForm):
    class Meta:
        model= Form
        fields ='__all__'
        widgets = {'password':forms.PasswordInput(),}
