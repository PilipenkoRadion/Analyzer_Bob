from django import forms


class TexAnalyzer(forms.Form):
    text = forms.CharField(widget=forms.Textarea)