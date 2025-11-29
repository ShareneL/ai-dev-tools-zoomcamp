from django import forms
from .models import TodoItem

class TodoItemForm(forms.ModelForm):
    class Meta:
        model = TodoItem
        fields = ['title', 'description', 'due_date', 'is_resolved']
        widgets = {
            'due_date': forms.DateInput(attrs={'type': 'date'}),
        }
