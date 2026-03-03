from django import forms
from testapp.models import Todo
class TodoForm(forms.Form):
    username=forms.CharField()
    email=forms.EmailField()
    password=forms.CharField(widget=forms.PasswordInput)
    # class Meta:
    #     model=Todo
    #     fields='__all__'

    < i class ="fi fi-ts-pen-field" > < / i >

    < i class ="fi fi-rr-trash" > < / i >