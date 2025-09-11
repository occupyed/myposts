from django import forms

class AddCommentForm(forms.Form):
    name = forms.CharField(max_length=100, label='Your Name')
    comment = forms.CharField(widget=forms.Textarea, label='Your Comment')
