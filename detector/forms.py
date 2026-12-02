from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
class RegisterForm(UserCreationForm):
    email=forms.EmailField(required=True)
    class Meta:
        model=User
        fields=("username","email","password1","password2")
class NewsForm(forms.Form):
    headline=forms.CharField(max_length=300,widget=forms.TextInput(attrs={"class":"form-control","placeholder":"News headline"}))
    article_text=forms.CharField(min_length=40,widget=forms.Textarea(attrs={"class":"form-control","rows":9,"placeholder":"Paste the full article or news content (minimum 40 characters)"}))
    source_url=forms.URLField(required=False,widget=forms.URLInput(attrs={"class":"form-control","placeholder":"Optional source URL"}))
