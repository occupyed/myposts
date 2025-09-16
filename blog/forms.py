from django import forms
from .models import Comment

class AddCommentForm(forms.Form):
    name = forms.CharField(max_length=100, label='Your Name')
    comment = forms.CharField(widget=forms.Textarea, label='Your Comment')

class CommentModelForm(forms.ModelForm):

    class Meta:
        model = Comment
        fields = ['author', 'content']