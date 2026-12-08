from django import forms
from .models import Comment


class Comment(forms.ModelForm):
    class Meta:
        model=Comment
        fields=['name','email','message']
