from django import forms
from .models import Contact,NewsLetter


class NameForm(forms.Form):
    name = forms.CharField(max_length=255)
    email = forms.EmailField()
    subject = forms.CharField(max_length=255)
    message = forms.CharField(widget=forms.Textarea)

class contactform(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ['name', 'email']

class NewsLetter(forms.ModelForm):

     class Meta:
        model = NewsLetter
        fields = ['email']