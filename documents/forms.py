from django import forms
from .models import Document


class DocumentForm(forms.ModelForm):

    class Meta:
        model = Document
        fields = ['file']

        widgets = {
            'file': forms.FileInput(
                attrs={
                    'class': 'form-control'
                }
            )
        }


class QuestionForm(forms.Form):

    question = forms.CharField(
        max_length=500,
        widget=forms.TextInput(
            attrs={
                'class': 'form-control',
                'placeholder': 'Ask a question about your documents...'
            }
        )
    )